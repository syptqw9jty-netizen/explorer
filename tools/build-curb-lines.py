"""Derive curb detail placement from the existing raised sidewalk boundary.
No new streets or historical claims; requires numpy and shapely.
"""
from pathlib import Path
import json, math, sys
import numpy as np
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union
from shapely.prepared import prep
from glbread import load

def build(root):
    parts=load(root/'w/t/t000.glb')
    faces=[Polygon(t[:,[0,2]]) for name,p,ix in parts if name=='Gehwegplatten' for t in p[ix]]
    walk=unary_union([p for p in faces if p.is_valid and p.area>1e-5]); inside=prep(walk)
    old=[]
    for name,p,ix in parts:
        if name!='Kalkstein':continue
        for t in p[ix]:
            x=t[:,[0,2]];d=((x[:,None]-x[None])**2).sum(2);a,b=np.unravel_index(d.argmax(),d.shape)
            if d[a,b]>.001:old.append(LineString([x[a],x[b]]))
    existing=unary_union(old).buffer(.025)
    segments=[]
    polygons=list(walk.geoms) if hasattr(walk,'geoms') else [walk]
    seen=set()
    for poly in polygons:
        for ring in [poly.exterior,*poly.interiors]:
            coords=list(ring.coords)
            for aa,bb in zip(coords,coords[1:]):
                a,b=np.array(aa),np.array(bb);delta=b-a;length=np.linalg.norm(delta)
                if length<.08:continue
                line=LineString([a,b]);mid=(a+b)/2
                # Reject boundaries next to buildings, and triangulation seams.
                if line.intersection(existing).length<length*.94:continue
                tangent=delta/length;normal=np.array([-tangent[1],tangent[0]])
                plus=inside.contains(Point(mid+normal*.065));minus=inside.contains(Point(mid-normal*.065))
                if plus==minus:continue
                if not plus:normal=-normal
                key=tuple(sorted([tuple(np.round(a,3)),tuple(np.round(b,3))]))
                if key in seen:continue
                seen.add(key)
                segments.append([*np.round(a,4),*np.round(b,4),*np.round(normal,6),.12])
    result={'version':1,'basis':'Existing t000 Gehwegplatten/Kalkstein geometry; reconstructed stone detailing','metres':round(sum(math.hypot(s[2]-s[0],s[3]-s[1]) for s in segments),1),'segments':segments}
    target=root/'w/natur/bordsteine.json';target.write_text(json.dumps(result,separators=(',',':'))+'\n')
    print(len(segments),'segments;',result['metres'],'metres;',target.stat().st_size,'bytes')
    return walk,segments
if __name__=='__main__':build(Path(__file__).resolve().parents[1]/'daemmerungsrand')
