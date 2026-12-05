"""Remove procedural vegetation/decorations obstructing existing paved circulation.
Only NAT decorations are changed; authored scene props and building assets stay intact.
Run after changes to the street surfaces. Requires numpy, shapely.
"""
from pathlib import Path
import json,subprocess,re
import numpy as np
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
from shapely.prepared import prep
from glbread import load
root=Path(__file__).resolve().parents[1]
p=root/'daemmerungsrand/westerntor.html';s=p.read_text();start=s.index('var NAT=');end=s.index('/* Stadt und Natur: feste',start)
code=s[start:end]
r=subprocess.run(['node','-e',"let V3=function(){};"+code+";console.log(JSON.stringify({P:NAT.P,KR:NAT.KR}));"],capture_output=True,text=True,check=True)
data=json.loads(r.stdout)
roads=[];walks=[]
for name,verts,indices in load(root/'daemmerungsrand/w/t/t000.glb'):
 if name!='Fahrweg' and not name.startswith(('Fahrbahn','Gehwegplatten')):continue
 for t in verts[indices]:
  q=Polygon(t[:,[0,2]])
  if q.is_valid and q.area>1e-6:(walks if name.startswith('Gehweg') else roads).append(q)
# Preserve a narrow outer furnishing band; reserve the main walking surface and roadway.
road_only=prep(unary_union(roads).buffer(.25))
blocked=prep(unary_union(roads).buffer(.25).union(unary_union(walks).buffer(-.35)))
tree_blocked=prep(unary_union(roads).union(unary_union(walks)).buffer(.4))
def clear(x,z):return not blocked.covers(Point(x,z))
counts={}
for k,old in data['P']['K'].items():
 new=[v for v in old if (not road_only.covers(Point(v[1],v[2]))) and (v[0]<44 or clear(v[1],v[2]))];counts['decor']=counts.get('decor',0)+len(old)-len(new);data['P']['K'][k]=new
old=data['P']['B'];data['P']['B']=[v for v in old if not tree_blocked.covers(Point(v[1],v[2]))];counts['trees']=len(old)-len(data['P']['B'])
old=data['KR'];data['KR']=[v for v in old if not tree_blocked.covers(Point(v[0],v[1]))];counts['farTrunks']=len(old)-len(data['KR'])
# KR precedes P in the inline object; replace only that numeric array.
start_kr=code.index('\n KR:')+5
_,end_kr=json.JSONDecoder().raw_decode(code[start_kr:])
code=code[:start_kr]+json.dumps(data['KR'],separators=(',',':'))+code[start_kr+end_kr:]
a=code.index(' P:');code=code[:a]+' P:'+json.dumps(data['P'],separators=(',',':'))+'};\n\n'
p.write_text(s[:start]+code+s[end:]);print(json.dumps(counts))
