"""Lichtfassung Theo. Quellen sind die Projektlaterne und zwei unveränderte Fenstermodule der 06.
Aufruf aus der 07 mit python bauquelle/licht07.py ../MOD-THEODORIANUM-06
"""
from pruefmesh import *
from PIL import Image
from shapely import Point,Polygon,LineString
from copy import deepcopy
from io import BytesIO
import sys,hashlib
D=Path(__file__).resolve().parents[1]
src=Path(sys.argv[1]) if len(sys.argv)>1 else D.parent/'MOD-THEODORIANUM-06'
def load(p):
 b=p.read_bytes();l=struct.unpack_from('<I',b,12)[0];g=json.loads(b[20:20+l]);return g,bytearray(b[28+l:28+l+g['buffers'][0]['byteLength']])
def save(p,g,b):
 g['buffers'][0]['byteLength']=len(b)
 g['asset']['generator']='Paderborn 1933 · Licht 07'
 s=json.dumps(g,separators=(',',':'),ensure_ascii=False).encode();s+=b' '*(-len(s)%4)
 b+=bytes(-len(b)%4);p.write_bytes(struct.pack('<4sIII4s',b'glTF',2,len(s)+len(b)+28,len(s),b'JSON')+s+struct.pack('<I4s',len(b),b'BIN\0')+b)
def write(name,obj):(D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def picture(arr):
 f=BytesIO();Image.fromarray(np.uint8(np.clip(arr,0,255))).save(f,format='JPEG',quality=92,optimize=True);return f.getvalue()
def add(g,b,v,tar=None):
 b+=bytes(-len(b)%4);k=len(g['bufferViews']);info={'buffer':0,'byteOffset':len(b),'byteLength':len(v)}
 if tar:info['target']=tar
 g['bufferViews'].append(info);b.extend(v);return k
def tex(g,b,v,name):
 k=len(g['textures']);g['textures'].append({'source':len(g['images']),'name':name})
 g['images'].append({'bufferView':add(g,b,v),'name':name,'mimeType':'image/jpeg'})
 return {'index':k}
def setem(m,em):
 m['emissiveFactor']=[0,0,0];m.setdefault('extras',{}).update(abend_emissive_linear=em,tag_emissive_linear=[0,0,0])
H=json.loads((D/'hoehenprofil.json').read_text())
S=np.array(H['gehweg_stationen_x_z_bord_z_gegen_y_gehweg_z_innen'])
stair=Polygon(np.array(H['tor_lokal_xz'])+np.array([[v,t]for v,t in [(-1.967,0),(1.967,0),(1.967,2),(-1.967,2)]])@np.array([H['querachse'],H['normal_zum_kamp']]))
edge=LineString(S[:,:2]);gm=Polygon(H['boden']['lokal_xz_m'])
F=np.vstack([f for m,f in glb(D/'gehsteig.glb')])
def top(x,z):
 q=F[:,:,::2];a,b,c=q.transpose(1,0,2);r=b-a;t=c-a;h=np.array([x,z])-a;cross=lambda r,t:r[:,0]*t[:,1]-r[:,1]*t[:,0]
 ix=np.where(abs(cross(r,t))>1.e-10)[0]
 det=cross(r,t)[ix];u=cross(h,t)[ix]/det;v=cross(r,h)[ix]/det
 good=(u>=0)&(v>=0)&(u+v<=1)
 return (F[ix,0,1]*(1-u-v)+F[ix,1,1]*u+F[ix,2,1]*v)[good].max()
lamps=[]
for ident,x,z,ang in [('TH07-A',3.1,30.88,-.282),('TH07-B',-11.6,30.88,.081)]:
 p=Point(x,z);y=top(x,z)
 xx,zz=welt([x,z]);yy=y+1.145
 assert abs(y-np.interp(x,S[:,0],S[:,3]))<.002
 pts=[top(x+.185*math.cos(a),z+.185*math.sin(a))for a in np.arange(0,6.28,.19)]
 # The flange has a small lip sunk into the stone by 9 or 27 mm.
 lamps.append(dict(id=ident,lokal_xyz_m=[x,round(float(y-(.009 if x>0 else .027)),6),z],welt_xyz_m=[round(xx,6),round(yy-(.009 if x>0 else .027),6),round(zz,6)],gehweghoehe_welt_m=round(yy,6),rotation_lokal_rad=ang,drehung_welt_rad=ang+H['rotation_y_rad'],glasmitte_ueber_fuss_m=3.3235,deckel_ueber_fuss_m=3.8706,standflaeche_radius_m=.20,abstand_mitte_bord_m=round(edge.distance(p),3),abstand_mitte_treppenfeld_m=round(stair.distance(p),3),abstand_mitte_schulgrund_m=round(gm.distance(p),3),punkte_unter_standring=len(pts),belagsprofil_min_max_lokal_m=[round(float(min(pts)),4),round(float(max(pts)),4)]))
print(lamps)
# Repack the existing CC0 source for the module. Preserve alpha in the glass.
file=Path(__file__).with_name('ph_street_lamp_01.glb')
g,raw=load(file);b=bytearray()
for i,bv in enumerate(g['bufferViews']):
 v=raw[bv.get('byteOffset',0):bv.get('byteOffset',0)+bv['byteLength']]
 for j,im in enumerate(g['images']):
  if im['bufferView']!=i:continue
  ph=Image.open(BytesIO(v));ph.thumbnail((1024,1024)if j==0 else (512,512),Image.Resampling.LANCZOS)
  ph.info.clear();out=BytesIO();ph.save(out,format='JPEG' if im['mimeType']=='image/jpeg' else 'PNG',optimize=True,quality=91);v=out.getvalue()
  im['name']=('K07_Guss'if j==0 else 'K07_Laternenglas')
  (D/'texturen'/(im['name']+('.jpg' if j==0 else '.png'))).write_bytes(v)
 b+=bytes(-len(b)%4);bv.update(byteLength=len(v),byteOffset=len(b));b+=v
for i,m in enumerate(g['materials']):
 m['name']=['K07_Eisenguss','K07_Laternenglas','K07_Leuchtkoerper'][i]
 pr=m['pbrMetallicRoughness'];pr['roughnessFactor']=[.54,.23,.26][i]
 if i==0:pr['metallicFactor']=.24
 if i==1:setem(m,[.84,.438,.137])
 if i==2:setem(m,[5.8,3.55,1.49])
g['asset']['copyright']='Street Lamp 01 • Poly Haven CC0. Adaption für Paderborn 1933.'
g['nodes']=[{'mesh':0,'name':'K07_Mastleuchte'}];g['scenes']=[{'nodes':[0]}];g['scene']=0
save(D/'wiederverwendung'/'Kamp_Laterne_07.glb',g,b)
g['nodes']=[dict(mesh=0,name=m['id'],translation=m['lokal_xyz_m'],rotation=[0,math.sin(m['rotation_lokal_rad']/2),0,math.cos(m['rotation_lokal_rad']/2)],extras=dict(standort='Vorschlag',glasmitte_m=3.3235)) for m in lamps]
g['scenes'][0]['nodes']=[0,1]
save(D/'kamplicht.glb',g,b)
# Separate material indices on selected EXISTING panes, retaining geometry / both UV sets / AO.
windows=[]
for key,sets in [('fenster_hof',[[24,25,47],[18,68]]),('fenster_rueck',[[76],[110]])]:
 g,b=load(src/(key+'.glb'))
 ps=g['meshes'][0]['primitives'];p=next(x for x in ps if g['materials'][x['material']]['name']=='TH_Scheibe')
 a=g['accessors'][p['indices']];v=g['bufferViews'][a['bufferView']]
 assert a['componentType']==5123
 ids=np.frombuffer(b,dtype='<u2',offset=v['byteOffset']+a.get('byteOffset',0),count=a['count']).reshape(-1,6).copy()
 fi=next(f for m,f in glb(src/(key+'.glb'))if m=='TH_Scheibe').reshape(-1,6,3)
 mt=g['materials'][p['material']]
 setem(mt,[.003,.0024,.0016]);off=sorted(set(range(len(ids)))-set(sum(sets,[])))
 assert len(off)+sum(map(len,sets))==len(ids)
 for j,sel in enumerate(sets):
  mat=deepcopy(mt);mat['name']='K07_'+key+['_Arbeitslicht','_Flurlicht'][j]
  em=[[.78,.355,.109],[.33,.16,.051]][j]
  setem(mat,em)
  Y,X=np.mgrid[0:128,0:128]/127
  field=.47+.51*np.exp(-((X-.38-.22*j)**2/.22+(Y-.25)**2/.20))-.20*Y
  field*=1-.14*np.cos(31*X+.18*np.sin(Y*4))**12
  field*=1-.13*np.exp(-((X-.94)/.07)**2)-.08*np.exp(-((X-.06)/.065)**2)
  raw=picture(np.stack([field**.54,field**.60,field**.68],2)*255)
  name=mat['name']+'_Emission'
  (D/'texturen'/(name+'.jpg')).write_bytes(raw)
  mat['emissiveTexture']=tex(g,b,raw,name)
  mkey=len(g['materials']);g['materials'].append(mat)
  for ix in sel:windows.append(dict(modul=key+'.glb',position_lokal_xyz_m=fi[ix].mean(0).round(5).tolist(),material=mat['name'],abend_emissive_linear=em))
  ni=len(g['accessors']);g['accessors'].append(dict(bufferView=add(g,b,ids[sel].tobytes(),34963),componentType=5123,count=len(sel)*6,type='SCALAR'))
  ps.append(dict(p,material=mkey,indices=ni))
 offset=v['byteOffset']+a.get('byteOffset',0);b[offset:offset+len(off)*12]=ids[off].tobytes()
 a['count']=len(off)*6;v['byteLength']=len(off)*12
 for k in ['min','max']:a.pop(k,None)
 save(D/(key+'.glb'),g,b)
 print(key,len(off),len(fi))
write('licht.json',dict(version=7,standorte='Vorschlag für 1933. Keine nachgewiesenen Lampenpunkte.',quellasset='https://polyhaven.com/a/street_lamp_01',position_gruppe_xyz=[575,1.145,-85],drehung_y_gruppe_rad=H['rotation_y_rad'],mastmodul='kamplicht.glb',einzelmodell='wiederverwendung/Kamp_Laterne_07.glb',masten=lamps,abstand_m=round(math.dist(*[m['lokal_xyz_m'][::2]for m in lamps]),3),fenster=windows,fenster_gesamt_scheiben=188,helligkeit='abend_emissive_linear × 2,2 × GLU.value, am Tag 0',lichtpool='Keine eingebettete Lichtquelle. Im Spiel bestehende LAT-Verwaltung verwenden. Der externe Betrachter bildet zwei nahe Poollichter nach.'))
