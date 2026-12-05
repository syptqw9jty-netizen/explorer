"""Rebuild city road-edge details from the complete existing street surface.

Requires numpy, scipy, shapely. Coordinates and heights are derived, not historical
survey evidence. No guessed street centreline, intersection caps or invented DEM.
Run from anywhere: python tools/build-road-edges.py
"""
from pathlib import Path
import json, math
import numpy as np
from shapely import set_precision
from shapely.geometry import Polygon, Point, LineString
from shapely.ops import unary_union
from shapely.prepared import prep
from shapely.strtree import STRtree
from glbread import load

ROOT=Path(__file__).resolve().parents[1]/'daemmerungsrand'

def polygons(tris):
    out=[]
    for t in tris:
        p=Polygon(t[:,[0,2]])
        if p.is_valid and p.area>1e-6:out.append(p)
    return out

def union(tris):
    return unary_union([set_precision(p,.001) for p in polygons(tris)])

class Surface:
    def __init__(self,tris):
        self.tris=np.asarray(tris)
        self.polys=polygons(self.tris)
        # The input must contain only non-degenerate triangles.
        assert len(self.polys)==len(self.tris)
        self.tree=STRtree(self.polys)
    def at(self,x,z,default=None):
        pt=Point(x,z);best=None
        for i in self.tree.query(pt.buffer(.003)):
            if self.polys[i].distance(pt)>.003:continue
            p=self.tris[i];a,b,c=p[:,[0,2]]
            v=np.linalg.solve(np.array([b-a,c-a]).T,np.array([x,z])-a)
            y=p[0,1]+v[0]*(p[1,1]-p[0,1])+v[1]*(p[2,1]-p[0,1])
            if best is None or y>best:best=float(y)
        return default if best is None else best

def clean(ts):
    ts=np.asarray(ts);p=ts[:,:,[0,2]]
    a=p[:,1]-p[:,0];b=p[:,2]-p[:,0]
    return ts[np.abs(a[:,0]*b[:,1]-a[:,1]*b[:,0])>2e-6]

def main():
    parts=load(ROOT/'w/t/t000.glb')
    roads=clean(np.concatenate([p[ix] for n,p,ix in parts if n=='Fahrweg' or n.startswith('Fahrbahn')]))
    walks=clean(np.concatenate([p[ix] for n,p,ix in parts if n=='Gehwegplatten']))
    ground=clean(np.concatenate([p[ix] for n,p,ix in parts if n in ['Boden','Höfe','Gehwegplatten','Kiesweg']]))
    waters=clean(np.concatenate([p[ix] for n,p,ix in parts if n=='Wasser']))
    road=union(roads).difference(union(walks)).buffer(.004,join_style=2).buffer(-.004,join_style=2).simplify(.008)
    water=union(waters).buffer(.7)
    dry=road.difference(water)
    rs,gs,ws=Surface(roads),Surface(ground),Surface(walks)
    nav=json.loads((ROOT/'w/stadt_nav.json').read_text())
    buildings=unary_union([Polygon([(x,-z) for x,z in p]).buffer(.14) for p in nav['blockers'] if len(p)>2])
    # Water edges and house boundaries must not acquire fictitious road furniture.
    forbidden=prep(water.union(buildings))
    inside=prep(road)
    old=json.loads((ROOT/'w/natur/bordsteine.json').read_text())['segments']
    oldlines=None
    segments=[]
    for s in old:
        length=math.hypot(s[2]-s[0],s[3]-s[1]);count=max(1,math.ceil(length/3))
        for k in range(count):
            a=np.array(s[:2])+(np.array(s[2:4])-s[:2])*k/count
            b=np.array(s[:2])+(np.array(s[2:4])-s[:2])*(k+1)/count
            n=np.array(s[4:6]);m=(a+b)/2
            if forbidden.contains(Point(m)):continue
            # Existing raised curb, road-facing normal is the opposite of n.
            if not inside.covers(Point(m-n*.24)):continue
            y0=rs.at(*(a-n*.24),.015);y1=rs.at(*(b-n*.24),y0)
            w0=ws.at(*(a+n*.08),y0+.11);w1=ws.at(*(b+n*.08),y1+.11)
            segments.append([*a,*b,*n,w0,w1,y0,y1,0,w0,w1])
    oldlines=unary_union([LineString([s[:2],s[2:4]]) for s in segments]).buffer(.08)
    polys=list(road.geoms) if hasattr(road,'geoms') else [road]
    rejected=0
    for poly in polys:
        if poly.area<.3:continue
        for ring in [poly.exterior,*poly.interiors]:
            if LineString(ring).length<1:continue
            cs=list(ring.coords)
            for edge_index,(aa,bb) in enumerate(zip(cs,cs[1:])):
                a,b=np.array(aa),np.array(bb);delta=b-a;length=np.linalg.norm(delta)
                if length<.1:continue
                prev=a-np.array(cs[edge_index-1 if edge_index else -2])
                nxt=np.array(cs[(edge_index+2)%(len(cs)-1)])-b
                lp,ln=np.linalg.norm(prev),np.linalg.norm(nxt)
                if lp>max(8,length*2) and ln>max(8,length*2) and length<13:
                    if np.dot(prev/lp,nxt/ln)<-.94 and abs(np.dot(prev/lp,delta/length))<.25:continue
                count=max(1,math.ceil(length/2.5));n=np.array([-delta[1],delta[0]])/length
                mid=(a+b)/2
                # Outward normal, into the sidewalk/verge, independent of winding.
                if inside.covers(Point(mid+n*.08)):n=-n
                for k in range(count):
                    p=a+delta*k/count;q=a+delta*(k+1)/count;m=(p+q)/2
                    if oldlines.intersects(LineString([p,q])):continue
                    if forbidden.intersects(LineString([p-n*.4,q-n*.4])):rejected+=1;continue
                    if not inside.covers(Point(m-n*.45)):continue
                    # Suppress tiny sliver boundaries and artificial transverse road-end caps.
                    if not inside.covers(Point(m-n*1.1)):continue
                    y0=rs.at(*(p-n*.2));y1=rs.at(*(q-n*.2))
                    if y0 is None or y1 is None:continue
                    out0=gs.at(*(p+n*.62),-.17);out1=gs.at(*(q+n*.62),-.17)
                    # No lip against higher steps or building plinths.
                    if max(out0-y0,out1-y1)>.25:continue
                    central=((-260<m[0]<1030 and -690<m[1]<190) or (-620<m[0]<0 and 80<m[1]<350))
                    kind=1 if central else 2
                    lip=.045 if kind==1 else .018
                    segments.append([*p,*q,*n,y0+lip,y1+lip,y0,y1,kind,out0,out1])
    segments.sort(key=lambda s:(round(s[0],3),round(s[1],3),round(s[2],3),round(s[3],3)))
    segments=[[round(float(v),4 if i<4 else 6 if i<6 else 4) if i!=10 else int(v) for i,v in enumerate(s)] for s in segments]
    # Sparse candidate sites. The exact sewer layout in March 1933 is unknown.
    # Place no covers outside the core and avoid crossing tram rails or overlap.
    tracks=[]
    for n,p,ix in parts:
        if n=='Gleis':
            for t in p[ix]:
                d=((t[:,None,[0,2]]-t[None,:,[0,2]])**2).sum(2);i,j=np.unravel_index(d.argmax(),d.shape)
                if d[i,j]>.01:tracks.append(LineString([t[i,[0,2]],t[j,[0,2]]]))
    rail=unary_union(tracks).buffer(.65) if tracks else Polygon()
    grate=[];covers=[]
    # Longest pieces first avoids short mitres/corners; deterministic greedy spacing.
    candidates=sorted(enumerate(segments),key=lambda q:-(math.hypot(q[1][2]-q[1][0],q[1][3]-q[1][1])))
    for idx,s in candidates:
        if s[10]==2:continue
        x=(s[0]+s[2])/2;z=(s[1]+s[3])/2;nx,nz=s[4:6]
        if not (-510<x<1080 and -650<z<310):continue
        if math.hypot(s[2]-s[0],s[3]-s[1])<1.6:continue
        px,pz=x-nx*.32,z-nz*.32
        if any((px-g[0])**2+(pz-g[1])**2<43**2 for g in grate):continue
        footprint=Polygon([(px+nx*u-nz*v,pz+nz*u+nx*v) for u,v in [(-.255,-.255),(.255,-.255),(.255,.255),(-.255,.255)]])
        if not dry.covers(footprint) or forbidden.intersects(footprint) or rail.intersects(footprint):continue
        y=rs.at(px,pz)
        if y is None:continue
        def gradients(px,pz,y):
            lateral=(rs.at(px+nx*.10,pz+nz*.10,y)-rs.at(px-nx*.10,pz-nz*.10,y))/.20
            along=(rs.at(px-nz*.10,pz+nx*.10,y)-rs.at(px+nz*.10,pz-nx*.10,y))/.20
            return [round(along,6),round(lateral,6)]
        grate.append([round(px,4),round(pz,4),round(y+.006,4),nx,nz,idx,*gradients(px,pz,y)])
        px,pz=x-nx*2.15,z-nz*2.15
        if any((px-g[0])**2+(pz-g[1])**2<96**2 for g in covers):continue
        footprint=Point(px,pz).buffer(.46)
        if not dry.covers(footprint) or forbidden.intersects(footprint) or rail.intersects(footprint):continue
        y=rs.at(px,pz)
        if y is not None:covers.append([round(px,4),round(pz,4),round(y+.004,4),nx,nz,idx,*gradients(px,pz,y)])
    def total(kind):return round(sum(math.hypot(s[2]-s[0],s[3]-s[1]) for s in segments if s[10]==kind),1)
    report={'version':2,'basis':'Derived from the existing complete t000 street graph. Historical types reconstructed; exact drain positions unproven.',
      'fields':['x0','z0','x1','z1','normal_x','normal_z','curb_y0','curb_y1','road_y0','road_y1','kind','outer_y0','outer_y1'],
      'kinds':{'0':'existing raised sidewalk curb','1':'low urban stone edge and paved gutter','2':'peripheral gravel shoulder'},
      'metres':sum(total(k) for k in range(3)),'byKindMetres':{str(k):total(k) for k in range(3)},'segments':segments,'inlets':grate,'covers':covers,
      'limits':{'sourceCityHeightRange':[float(roads[:,:,1].min()),float(roads[:,:,1].max())],'note':'City source road mesh is almost flat. This is not a new city topographic survey. Rural slopes are sampled from live rendered road meshes.'}}
    dst=ROOT/'w/natur/strassenraender.json';dst.write_text(json.dumps(report,separators=(',',':'),ensure_ascii=False)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ['segments','inlets','covers','fields']},indent=2));print('segments',len(segments),'inlets',len(grate),'covers',len(covers),'bytes',dst.stat().st_size)
    # Review map is generated on demand outside the repository.
    if __import__('os').environ.get('ROAD_MAP'):
        import matplotlib;matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        from matplotlib.collections import LineCollection
        fig,ax=plt.subplots(figsize=(13,10))
        for k,col in [(0,'#c64c26'),(1,'#64604e'),(2,'#ac9a65')]:
            ax.add_collection(LineCollection([[s[:2],s[2:4]] for s in segments if s[10]==k],colors=col,linewidths=.65))
        ax.scatter([g[0] for g in grate],[g[1] for g in grate],s=7,c='#225e83',label='Inlets')
        ax.scatter([g[0] for g in covers],[g[1] for g in covers],s=8,c='#222222',label='Covers')
        ax.set_aspect('equal');ax.set_xlim(-900,1300);ax.set_ylim(600,-1100);ax.grid(alpha=.2);ax.legend();fig.savefig(__import__('os').environ['ROAD_MAP'],dpi=140)
if __name__=='__main__':main()
