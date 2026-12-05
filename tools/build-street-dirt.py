"""Pack two CC0 ambientCG sources into one RGB+mask texture (one GPU sampler).
Usage: python tools/build-street-dirt.py Ground049C_1K-JPG.zip Leaking009_1K-PNG.zip
"""
from pathlib import Path
import hashlib,io,json,sys,zipfile
from PIL import Image
root=Path(__file__).resolve().parents[1]/'daemmerungsrand/w/natur'
a,b=map(Path,sys.argv[1:3]);za,zb=zipfile.ZipFile(a),zipfile.ZipFile(b)
def read(z,n):return Image.open(io.BytesIO(z.read(n)))
# RGB: actual dirt/gravel colour. A: independent runoff opacity, not transparency.
color=read(za,'Ground049C_1K-JPG_Color.jpg').convert('RGB')
mask=read(zb,'Leaking009_1K-PNG_Opacity.png').convert('L')
outputs=[]
for size in [512,1024]:
 im=color.resize((size,size),Image.Resampling.LANCZOS).convert('RGBA');im.putalpha(mask.resize((size,size),Image.Resampling.LANCZOS))
 p=root/f'strassenschmutz-{size}.webp';im.save(p,quality=88,method=6,exact=True);outputs.append({'file':p.name,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
manifest={'license':'CC0-1.0','author':'Lennart Demes / ambientCG','sources':[{'id':'Ground049C','url':'https://ambientcg.com/view?id=Ground049C','download':'https://ambientcg.com/get?file=Ground049C_1K-JPG.zip','archiveSha256':hashlib.sha256(a.read_bytes()).hexdigest(),'use':'RGB dirt and grit blended into joints and gutters'},{'id':'Leaking009','url':'https://ambientcg.com/view?id=Leaking009','download':'https://ambientcg.com/get?file=Leaking009_1K-PNG.zip','archiveSha256':hashlib.sha256(b.read_bytes()).hexdigest(),'use':'Opacity only, packed in A as restrained edge runoff; green colour is NOT used'}],'licenseUrl':'https://docs.ambientcg.com/license/','channels':{'RGB':'Ground049C sRGB (decode in shader)','A':'Leaking009 linear opacity mask, not surface transparency'},'outputs':outputs}
(root/'strassenschmutz-quellen.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n');print(json.dumps(outputs))
