import sys, json, io, glob, os, subprocess
sys.path.insert(0,'/home/claude/werk')
import numpy as np
from PIL import Image
from gio import GLB
import aobake
def tri_area(P,I):
    a=P[I[:,0]];b=P[I[:,1]];c=P[I[:,2]];return 0.5*np.linalg.norm(np.cross(b-a,c-a),axis=1)
def ana(f):
    g=GLB(f);j=g.j;r={}
    sz=[Image.open(io.BytesIO(b)).size for b in g.img]
    r['bilder']=len(sz);r['maxpx']=max([max(s) for s in sz],default=0)
    r['gpu_mb']=round(sum(w*h*4*4/3 for w,h in sz)/1e6,1)
    PR=aobake.prim_list(g);r['dreiecke']=int(sum(len(q['I']) for q in PR))
    # AO density per material (texels per meter, median over prims with occlusion)
    occ=[];dens=[]
    mats=j.get('materials',[])
    for q in PR:
        mi=q['p'].get('material');m=mats[mi] if mi is not None else {}
        ot=m.get('occlusionTexture')
        if not ot: continue
        tc=ot.get('texCoord',0);im=j['textures'][ot['index']]['source'];w,h=sz[im];occ.append(max(w,h))
        a=q['p']['attributes'].get('TEXCOORD_%d'%tc);uv=g.acc[a].f() if a is not None else None
        if uv is None: continue
        I=q['I'];A=tri_area(q['P'],I).sum()
        u=uv[I];ua=0.5*np.abs((u[:,1,0]-u[:,0,0])*(u[:,2,1]-u[:,0,1])-(u[:,2,0]-u[:,0,0])*(u[:,1,1]-u[:,0,1])).sum()*w*h
        if A>0.5: dens.append(np.sqrt(ua/A))
    r['ao_px']=f"{min(occ)}-{max(occ)}" if occ else '-'
    r['ao_texel_m']=round(float(np.median(dens)),1) if dens else 0
    r['ao_texel_m_min']=round(float(np.min(dens)),1) if dens else 0
    P=np.concatenate([q['P'] for q in PR]);r['masse']=(P.max(0)-P.min(0)).round(2).tolist()
    r['ext']=j.get('extensionsUsed',[])
    r['mb']=round(os.path.getsize(f)/1e6,2)
    return r
out={}
for f in sorted(glob.glob('/home/claude/zl/**/*.glb',recursive=True)):
    k=f.replace('/home/claude/zl/','')
    try: out[k]=ana(f)
    except Exception as e: out[k]={'fehler':repr(e)[:200]}
    print(k,out[k],flush=True)
json.dump(out,open('/home/claude/out/analyse.json','w'),indent=1)
