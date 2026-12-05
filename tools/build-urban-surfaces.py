"""One street topology for paving, kerbs, vegetation and walking heights.

Rebuild from the immutable pre-repair tile (git history), never from its own
output. Requires numpy, scipy, shapely >= 2.1, Pillow. Optional --source original.glb.
All coordinates are inherited game coordinates, NOT a historical cadastral survey.
"""
from pathlib import Path
import argparse, hashlib, json, math, struct, subprocess, tempfile
import numpy as np
import shapely
from shapely.geometry import Polygon, Point, LineString, box
from shapely.ops import unary_union
from shapely.strtree import STRtree
from PIL import Image, ImageDraw
from glbread import load

REPO=Path(__file__).resolve().parents[1]
ROOT=REPO/'daemmerungsrand'
BASE='89fb126b3c58d749f75d52a2760d520da3a308b1'
# Existing old-town street network; generous margins include the Western gate.
CORE=Polygon([(-220,180),(-225,-185),(125,-300),(205,-585),(520,-730),(930,-685),(1090,-460),(1090,-110),(865,85),(410,100),(155,55),(-80,180)])

def poly_parts(g):
    if g.is_empty:return []
    if g.geom_type=='Polygon':return [g]
    return [p for q in g.geoms for p in poly_parts(q)] if hasattr(g,'geoms') else []

def tidy(g):
    return shapely.set_precision(shapely.make_valid(g),.002)

def union(ts):
    return unary_union([tidy(Polygon(t[:,[0,2]])) for t in ts if Polygon(t[:,[0,2]]).area>1e-6])

def triangulate(g):
    out=[]
    for p in poly_parts(g):
        if p.area<.00001:continue
        out.extend(np.asarray(t.exterior.coords)[:3] for t in shapely.constrained_delaunay_triangles(p).geoms)
    return np.asarray(out,dtype='f8').reshape(-1,3,2)

class Heights:
    def __init__(self,tri):
        self.t=tri;self.ps=[Polygon(t[:,[0,2]]) for t in tri];self.tree=STRtree(self.ps)
        self.cache={}
    def at(self,x,z):
        key=(round(float(x),3),round(float(z),3))
        if key in self.cache:return self.cache[key]
        point=Point(x,z);hits=self.tree.query(point,predicate='intersects')
        i=hits[0] if len(hits) else self.tree.nearest(point)
        t=self.t[i];a,b,c=t[:,[0,2]]
        weights=np.linalg.solve(np.array([b-a,c-a]).T,np.array([x,z])-a)
        y=float(t[0,1]+weights[0]*(t[1,1]-t[0,1])+weights[1]*(t[2,1]-t[0,1]))
        y=min(float(t[:,1].max()),max(float(t[:,1].min()),y))
        self.cache[key]=y;return y

def surfaces(source):
    parts=load(source)
    get=lambda names:np.concatenate([p[ix] for n,p,ix in parts if n in names])
    road_tri=get(['Fahrweg']);heights=Heights(road_tri)
    # Weld sub-centimetre T-junction cracks before deriving road widths. Without
    # this step, an internal mesh seam becomes a false transverse sidewalk.
    raw=union(road_tri).buffer(.01,join_style=2).buffer(-.01,join_style=2)
    oldwalk=union(get(['Gehwegplatten']))
    detail=union(get(['Fahrbahn · historisches Kopfsteinformat']))
    water=union(get(['Wasser'])).buffer(.5)
    nav=json.loads((ROOT/'w/stadt_nav.json').read_text())
    houses=tidy(unary_union([tidy(Polygon([(x,-z) for x,z in p])) for p in nav['blockers'] if len(p)>2 and Polygon(p).area>10]))
    # Mirror the live GK replacement footprints, so removed filler houses cannot
    # leave grass-shaped holes in the new sidewalk. Authored landmarks stay protected.
    replacement_cuts=[];replacement_houses=[]
    reg=ROOT/'w/gk/reg.json'
    if not reg.exists():raise FileNotFoundError('Hydrate w/gk/reg.json before rebuilding')
    for e in json.loads(reg.read_text()):
        if e['a'] not in ['m','x']:continue
        x=(e['g'][0]+e['g'][2])/2;z=(e['g'][1]+e['g'][3])/2
        guards=[(0,0,120),(512,-180,105),(385,-55,130),(658,-384,95),(857.3,-398.4,45),(483.5,-518.5,40),(-414.4,274.6,110)]
        if any(math.hypot(x-a,z-b)<r for a,b,r in guards) or (-550<x<-129 and 75<z<303):continue
        b,m=e['b'],e['m']
        def footprint(pad):
            return tidy(Polygon([(m[0]*u+m[2]*v+m[3],m[8]*u+m[10]*v+m[11]) for u,v in [(b[0]-pad,b[1]-pad),(b[2]+pad,b[1]-pad),(b[2]+pad,b[3]+pad),(b[0]-pad,b[3]+pad)]]))
        replacement_cuts.append(tidy(Polygon(e['w'])) if e['a']=='x' else footprint(.8))
        if e['a']=='m':replacement_houses.append(footprint(0))
    houses=tidy(houses.difference(unary_union(replacement_cuts)).union(unary_union(replacement_houses)))
    green=union(get(['Ufergrün']))
    # The 560,000 m² Wiese in t000 is a background, not a mapped park.
    grass=[]
    for tile in json.loads((ROOT/'w/t/index.json').read_text()):
        if tile['f']=='t000.glb' or tile['n'].startswith('T01'):continue
        if not CORE.intersects(Point(tile['x'],tile['z']).buffer(tile['r'])):continue
        for n,p,ix in load(ROOT/'w/t'/tile['f']):
            if n.startswith(('Wiese','Ufergrün')):grass.extend(p[ix])
    if grass:green=green.union(union(np.asarray(grass)))
    # Honor the authored Rosenstrasse road and sidewalks, including their heights.
    rp=load(ROOT/'v/m/rosenstrasse_m.glb');authored=[]
    for n,p,ix in rp:
        if n in ['walk','cobbles','gravel']:authored.extend(p[ix])
    special=union(np.asarray(authored)).buffer(.015)
    protected=tidy(water.union(green).union(special))
    zone=tidy(CORE.difference(protected))
    # Broad source Fahrweg includes sidewalks. Its continuous interior removes the
    # old rectangular cap at x~192 without extending any street centreline.
    interior=raw.buffer(-1.55,join_style=2).buffer(0)
    # Retain tiny lanes that have no room for two sidewalks; no street can vanish.
    narrow=raw.difference(interior.buffer(1.65,join_style=2))
    lanes=unary_union([p for p in poly_parts(narrow) if p.area>12 and p.minimum_rotated_rectangle.area/p.area<6])
    interior=interior.union(lanes)
    street=tidy(raw.union(oldwalk).union(detail))
    # Collision footprints include invisible safety margins. They must never cut
    # grass holes into paving: let frontage paving continue slightly under houses.
    basewalk=street.difference(interior).intersection(zone)
    # Existing walking bands outside the old-town repair remain untouched.
    outsidewalk=oldwalk.difference(zone)
    # Bridge the source envelope to nearby fronts. Buffer only existing street and
    # building outlines; no screen-space decals or independent guessed rectangles.
    front=street.buffer(9.0,join_style=2).intersection(houses.buffer(5.25,join_style=2))
    front=front.intersection(zone).difference(interior).difference(protected)
    candidate=tidy(basewalk.union(front))
    # Every paved extension must connect to a real street-side walking band.
    connected=[p for p in poly_parts(candidate) if p.area>.06 and p.intersection(basewalk).area>.015]
    walks=tidy(unary_union(connected).union(outsidewalk).difference(water))
    roads=tidy(street.difference(walks).difference(water.intersection(CORE)))
    # Never close a mapped road under an island of sidewalk: the source's inner
    # through corridor has priority, including under the previous end cap.
    walks=shapely.set_precision(unary_union(poly_parts(walks)),0)
    roads=unary_union(poly_parts(shapely.set_precision(roads,0).difference(walks)))
    assert roads.intersection(walks).area<1e-5, roads.intersection(walks).area
    assert walks.intersection(protected).intersection(zone).area<1e-5
    curb=tidy(roads.boundary.intersection(walks.buffer(.006)))
    return dict(roads=roads,walks=walks,heights=heights,houses=houses,water=water,green=green,protected=protected,special=special,zone=zone,raw=raw,oldwalk=oldwalk,curb=curb,parts=parts,basewalk=basewalk,front=front)

def patch_glb(source,s,destination):
    raw=Path(source).read_bytes();jlen=struct.unpack_from('<I',raw,12)[0];g=json.loads(raw[20:20+jlen]);blen=struct.unpack_from('<I',raw,20+jlen)[0];binary=bytearray(raw[28+jlen:28+jlen+blen])
    replace={'Fahrweg','Fahrbahn · historisches Kopfsteinformat','Gehwegplatten','Kalkstein'}
    g['meshes'][0]['primitives']=[p for p in g['meshes'][0]['primitives'] if g['materials'][p['material']]['name'] not in replace]
    def accessor(a,kind):
        a=np.asarray(a,dtype='<f4');binary.extend(b'\0'*((-len(binary))%4));off=len(binary);binary.extend(a.tobytes());bv=len(g['bufferViews']);g['bufferViews'].append({'buffer':0,'byteOffset':off,'byteLength':a.nbytes,'target':34962});idx=len(g['accessors']);g['accessors'].append({'bufferView':bv,'componentType':5126,'count':len(a),'type':kind,'min':a.min(0).tolist(),'max':a.max(0).tolist()});return idx
    counts={}
    def add(name,tri,uvscale=.5):
        if not len(tri):return
        normal=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]);size=np.linalg.norm(normal,axis=1);ok=size>1e-8;tri=tri[ok];normal=normal[ok]/size[ok,None];pos=tri.reshape(-1,3);norm=np.repeat(normal[:,None,:],3,1).reshape(-1,3)
        mat=next(i for i,m in enumerate(g['materials']) if m['name']==name)
        if name=='Gehwegplatten':g['materials'][mat]['doubleSided']=False
        g['meshes'][0]['primitives'].append({'attributes':{'POSITION':accessor(pos,'VEC3'),'NORMAL':accessor(norm,'VEC3'),'TEXCOORD_0':accessor(pos[:,[0,2]]*[uvscale,-uvscale],'VEC2')},'material':mat,'mode':4});counts[name]=len(tri)
    for name,key,offset in [('Fahrweg','roads',0),('Gehwegplatten','walks',.11)]:
        xz=triangulate(s[key]);tri=np.empty((len(xz),3,3));tri[:,:,[0,2]]=xz
        tri[:,:,1]=np.asarray([[s['heights'].at(*q)+offset for q in t] for t in xz])
        # Up-facing orientation regardless of planar triangulator winding.
        flip=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])[:,1]<0;tri[flip]=tri[flip][:,[0,2,1]];add(name,tri,.5 if key=='roads' else .5)
    # Continuous low-cost vertical faces. Near-field individual stones are only
    # decoration: the kerb must never disappear when the detail budget is full.
    sides=[]
    lines=list(s['curb'].geoms) if hasattr(s['curb'],'geoms') else [s['curb']]
    for line in lines:
        if line.geom_type!='LineString':continue
        for a,b in zip(list(line.coords),list(line.coords)[1:]):
            if math.dist(a,b)<.01:continue
            ya,yb=s['heights'].at(*a),s['heights'].at(*b)
            q=np.array([[a[0],ya,a[1]],[b[0],yb,b[1]],[b[0],yb+.11,b[1]],[a[0],ya+.11,a[1]]])
            mid=(np.array(a)+b)/2;delta=np.array(b)-a;n=np.array([-delta[1],delta[0]])/np.linalg.norm(delta)
            # Cross product of initial order faces left; stone face points roadward.
            if not s['roads'].covers(Point(mid+n*.02)):q=q[::-1]
            sides.extend([q[[0,1,2]],q[[0,2,3]]])
    add('Kalkstein',np.asarray(sides))
    g['buffers'][0]['byteLength']=len(binary)
    j=json.dumps(g,separators=(',',':'),ensure_ascii=False).encode();j+=b' '*((-len(j))%4);binary.extend(b'\0'*((-len(binary))%4));out=struct.pack('<4sII',b'glTF',2,12+8+len(j)+8+len(binary))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(binary),b'BIN\0')+binary
    destination.write_bytes(out);return counts

def paint_polygon(draw,g,origin,scale,fill):
    for p in poly_parts(g):
        draw.polygon([((x-origin[0])*scale,(z-origin[1])*scale) for x,z in p.exterior.coords],fill=fill)
        for ring in p.interiors:draw.polygon([((x-origin[0])*scale,(z-origin[1])*scale) for x,z in ring.coords],fill=0)

def update_masks(s):
    from stadtrand import vegetation
    p=ROOT/'w/natur/stadtwiesen.bin';field,x0,z0=vegetation(p)
    # Preserve the original height codes, not only the bool returned by vegetation.
    raw=subprocess.check_output(['git','show',BASE+':daemmerungsrand/w/natur/stadtwiesen.bin'],cwd=REPO);_,w,h,_,_=struct.unpack_from('<4sHHhh',raw);rows=np.frombuffer(raw,'<u4',h+1,12);runs=np.frombuffer(raw,'<u2',offset=12+rows.nbytes);codes=np.zeros((h,w),np.uint8)
    for z in range(h):
        a=0
        for v in runs[rows[z]:rows[z+1]]:b=v&4095;codes[z,a:b]=v>>12;a=b
    blocked=Image.new('L',(w*2,h*2));paint_polygon(ImageDraw.Draw(blocked),s['roads'].union(s['walks']).buffer(.38),[x0,z0],2,255)
    mask=np.array(blocked).reshape(h,2,w,2).max(axis=(1,3))>0;removed=int(np.count_nonzero(codes[mask]));codes[mask]=0
    rows=[0];runs=[]
    for row in codes:
        ends=np.r_[np.flatnonzero(row[:-1]!=row[1:])+1,w];runs.extend((ends.astype('u4')|(row[ends-1].astype('u4')<<12)).tolist());rows.append(len(runs))
    p.write_bytes(struct.pack('<4sHHhh',b'SGR1',w,h,x0,z0)+np.array(rows,'<u4').tobytes()+np.array(runs,'<u2').tobytes())
    # Repaint only newly defined circulation. Do not flatten collision or interiors.
    changed=[]
    if not (ROOT/'w/hoe/5_5.png').exists():raise FileNotFoundError('Hydrate w/hoe before rebuilding')
    for path in (ROOT/'w/hoe').glob('*.png'):
        i,j=map(int,path.stem.split('_'));origin=(-1250+i*250,-1350+j*250);bounds=box(origin[0],origin[1],origin[0]+250,origin[1]+250)
        if not s['walks'].intersects(bounds) and not s['oldwalk'].intersects(bounds):continue
        import io
        original=subprocess.check_output(['git','show',BASE+':'+str(path.relative_to(REPO))],cwd=REPO)
        base=np.asarray(Image.open(io.BytesIO(original)).convert('L')).copy();out=base.copy()
        for geom,height in [(s['roads'].intersection(CORE).difference(s['special']).difference(s['water']),3),(s['walks'],25)]:
            mask=Image.new('L',(500,500));paint_polygon(ImageDraw.Draw(mask),geom.intersection(bounds),origin,2,255);m=np.array(mask)>0
            # Base city height is 1–3 cm. 25/200=12.5 cm walking level.
            out[m&(base<140)]=height
        if np.any(out!=base):Image.fromarray(out).save(path,optimize=True);changed.append(path.name)
    return {'grassCellsCleared':removed,'heightTiles':changed}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--source');ap.add_argument('--review');args=ap.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        source=Path(args.source) if args.source else Path(tmp)/'t000.glb'
        if not args.source:source.write_bytes(subprocess.check_output(['git','show',BASE+':daemmerungsrand/w/t/t000.glb'],cwd=REPO))
        s=surfaces(source);counts=patch_glb(source,s,ROOT/'w/t/t000.glb');masks=update_masks(s)
        info={'version':1,'sourceCommit':BASE,'sourceSha256':hashlib.sha256(source.read_bytes()).hexdigest(),'basis':'Existing street and building geometry; inferred sidewalk widths and frontage paving, not historical survey','core':list(CORE.exterior.coords),'areasM2':{k:round(s[k].area,3) for k in ['roads','walks','raw','oldwalk']},'continuousCurbMetres':round(s['curb'].length,2),'roadWalkOverlapM2':round(s['roads'].intersection(s['walks']).area,8),'triangles':counts,**masks}
        (ROOT/'w/natur/innenstadt-boden.json').write_text(json.dumps(info,indent=2,ensure_ascii=False)+'\n')
        index=ROOT/'w/t/index.json';d=json.loads(index.read_text());next(t for t in d if t['f']=='t000.glb')['b']=(ROOT/'w/t/t000.glb').stat().st_size;index.write_text(json.dumps(d,separators=(',',':'),ensure_ascii=False))
        if args.review:
            import matplotlib;matplotlib.use('Agg')
            import matplotlib.pyplot as plt
            from matplotlib.collections import PolyCollection
            fig,axs=plt.subplots(2,2,figsize=(16,14))
            for ax,(label,limits) in zip(axs.flat,[('Westernstrasse',(0,390,-205,20)),('Westernstrasse Abschluss',(165,260,-142,-55)),('Rathaus / Markt',(440,730,-440,-115)),('Innenstadt',(-230,1100,-740,190))]):
                ax.set_facecolor('#738653')
                for key,col in [('roads','#969188'),('walks','#d9cdb6'),('houses','#494348'),('water','#729db8')]:
                    ax.add_collection(PolyCollection(triangulate(s[key]),facecolor=col,edgecolor='none'))
                ax.set_xlim(limits[:2]);ax.set_ylim(limits[3],limits[2]);ax.set_aspect('equal');ax.set_title(label);ax.grid(alpha=.2)
            fig.tight_layout();fig.savefig(args.review,dpi=130)
        print(json.dumps(info,indent=2))
if __name__=='__main__':main()
