"""Modellvorschlag Theodorianum 1933, Fassung 06. Alte GLBs bleiben unverändert.
Python 3, numpy, scipy, shapely>=2.1, Pillow. Ausgangspunkt ist die 05.
"""
from werkstein06 import *
from pruefmesh import welt
from shapely import Polygon,unary_union,constrained_delaunay_triangles,LineString,box,Point
from shapely.geometry.polygon import orient
from shapely.ops import substring
R=random.Random(193306)
ur=R.uniform
K=Model('stuetzmauer');B=Model('unterbau');P=Model('gehsteig');F=Model('kampfahrbahn')
pos=1.145
strasse=.015-pos
a,b,c,d,e=map(lambda p:A(p,float),[[-8.12,26.26],[-.85,27.04],[5.4,29.553],[9.046,31.02],[16.21,33.9]])
o=(c+d)/2;u=unit(d-c);n=A([-u[1],u[0]])
def pole(p,q):
 t=unit(q-p);return t,A([-t[1],t[0]])
def at(s,t):return o+s*u+t*n
def rect(p,q,x0,x1):
 t,w=pole(p,q);return [p+w*x0,q+w*x0,q+w*x1,p+w*x1]
def cube(M,mat,p,q,x0,x1,lo,hi,col=1.,bottom=False):
 M.prism(mat,rect(p,q,x0,x1),lo,hi,col,True,bottom)
def plan(p):return Polygon((A(p)-[507,737])*.104)
def cap(M,poly,y,m,col=1.,up=True):
 for tri in constrained_delaunay_triangles(poly).geoms:
  pts=[r3(q,y(q) if callable(y)else y) for q in list(tri.exterior.coords)[:3]]
  M.face(m,pts,col,Y if up else -Y)
def solid(M,poly,low,high,m,col=1,bottom=True):
 cap(M,poly,high,m,col)
 if bottom:cap(M,poly,low,m,.39,False)
 for loop in [orient(poly).exterior,*orient(poly).interiors]:
  v=list(loop.coords)
  for p,q in zip(v,v[1:]):
   if math.dist(p,q)<1e-5:continue
   M.face(m,[r3(p,low),r3(p,high),r3(q,high),r3(q,low)],.76*col)
def dump(name,dct):
 def convert(o):
  if isinstance(o,np.ndarray):return o.round(6).tolist()
  return float(o)
 (D/name).write_text(json.dumps(dct,default=convert,indent=2,ensure_ascii=False)+'\n')
def foundation():
 global body,hof,base
 shapes=[[(374,468),(507,446),(544,668),(404,690)],[(450,690),(545,672),(559,775),(465,795)],[(358,704),(450,688),(465,795),(374,815)],[(545,668),(838,620),(840,729),(559,776)],[(713,752),(840,731),(839,1063),(712,1063)],[(663,775),(714,766),(715,817),(665,824)],[(663,1012),(714,1012),(714,1063),(663,1063)]]
 body=unary_union([plan(p).buffer(.387,join_style=2) for p in shapes]).buffer(.18,join_style=2).buffer(-.18,join_style=2).simplify(.015)
 hof=Polygon([(-11,6.82),(6,3.98),(21.64,1.42),(21.5,33.9),e,b,a])
 base=body.union(hof).simplify(.004)
 solid(B,base,-1.37,-.087,'Fuge',.92)
 solid(B,body,-.103,.011,'Basalt',.83)
 # Horizontal stringcourse and jointed plinth around the building and open yard return.
 path=list(orient(base,sign=-1).exterior.coords)
 for i,(p,q) in enumerate(zip(path,path[1:])):
  p,q=A(p),A(q);t,w=pole(p,q);l=math.dist(p,q)
  if l<.22 or LineString([a,b,c,d,e]).distance(Point((p+q)/2))<.17:continue
  # The straight run alongside the lecture hall receives a dressed base.
  for j in range(4):
   h=-.107-.271*j
   xx=0
   while xx<l-.025:
    x1=min(l,xx+ur(.55,1.29))
    if l-x1<.27:x1=l
    col=ur(.61,.95)*(1-.105*j)
    cube(B,'Haustein',p+t*(xx+.006),p+t*(x1-.006),-.033,ur(.023,.036),h-.258,h,col*A([.82,.84,.83]))
    xx=x1
  top= .018 if body.distance(Point((p+q)/2))<.06 else -.02
  cube(B,'Haustein',p-.012*t,q+.012*t,-.04,.075,-.12,top,.69)
 # side stair down from the existing 5 steps at the far end of the cross wing.
 v=(A([838,620])-[507,737])*.104;z=(A([840,729])-[507,737])*.104
 t,w=pole(v,z);w=-w;r=v+.72*(z-v)
 for j in range(7):
  h=-.17*j;far=2.18+.31*j;wid=1.11+.015*j
  p=r-t*wid+w*(.23 if j==0 else far-.32);q=r+t*wid+w*(.23 if j==0 else far-.32)
  cube(B,'Haustein',p,q,-(1.95 if j==0 else .32),0,-1.35,h,.82)
  cube(B,'Haustein',r-t*wid+w*far,r+t*wid+w*far,-.017,.025,h-.059,h-.004,.99,True)
def pier_positions():
 return [a,(a+b)*.5,b,(b+c)*.5,c,d,(d+e)*.5,e]
def wall():
 global borders
 borders=[(a,b),(b,c),(d,e),(a,A([-11,6.82]))]
 # broken-course split limestone facing with inset mortar and bevelled irregular arrises
 for seg,(p,q) in enumerate(borders):
  if seg==3:
   # return runs toward the school, its face is to the left
   p,q=q,p
  t,w=pole(p,q);L=math.dist(p,q)
  dep=.25 if seg!=3 else .11
  cube(K,'Fuge',p-.03*t,q+.03*t,-.06,dep,-1.27,.001,.97)
  if seg!=3:
   # Less projecting facing on the existing panel below the hand-forged lattice.
   for r in range(2):
    v=.315-.15*r;ss=0.
    while ss<L-.02:
     hh=min(L,ss+ur(.28,.65))
     if L-hh<.2:hh=L
     cube(K,'Bruchstein',p+t*(ss+.004),p+t*(hh-.004),.182,ur(.208,.227),v-.143,v,ur(.57,.84))
     ss=hh
  joints=[-.098,-.257,-.448,-.594,-.812,-.964,-1.19]
  for j,(top,bot) in enumerate(zip(joints,joints[1:])):
   x=0
   while x<L-.01:
    end=min(L,x+ur(.222,.593)*(1.23 if seg==3 else 1))
    if L-end<.18:end=L
    fill=ur(.54,.98);warm=ur(-.05,.05)
    tint=A([1+warm,.99,1-warm])*fill*(.74 if j>=4 else .94)
    if R.random()<.14:tint*=A([.87,.93,.97])
    x0=x+.0045;x1=end-.0045;h0=bot+.005;h1=top-.005
    cr=[ur(.011,.043)for _ in range(4)]
    contour=[(x0+cr[0],h0),(x1-cr[1],h0),(x1,h0+.75*cr[1]),(x1,h1-cr[2]),(x1-.9*cr[2],h1),(x0+cr[3],h1),(x0,h1-.75*cr[3]),(x0,h0+cr[0])]
    h=ur(.012,.036)
    back=[];front=[];mid=(x0+x1)/2;mv=(h0+h1)/2
    for s,y in contour:
     s+=ur(-.004,.004);y+=ur(-.005,.005)
     back.append(r3(p+t*s+w*(dep-.004),y))
     sn=s+(mid-s)*.041;yn=y+(mv-y)*.082
     front.append(r3(p+t*sn+w*(dep+h+.018*(sn-mid)+.035*(yn-mv)),yn))
    K.face('Bruchstein',front,A([tint*(.81+.16*(f[1]-h0)/(h1-h0)) for f in front]),r3(w,0))
    for k in range(len(front)):
     # front boundary is counterclockwise in (s,y)
     K.face('Bruchstein',[back[k-1],back[k],front[k],front[k-1]],A([tint*.57,tint*.57,tint*.8,tint*.84]))
    x=end
  # projecting coping with a recessed drip below it
  count=math.ceil(L/.84)
  for j in range(count):
   l=p+t*(j*L/count+.003);r=p+t*((j+1)*L/count-.003)
   cube(K,'Haustein',l,r,-.029,dep+.069,-.103,.015,ur(.65,.92),True)
   cube(K,'Haustein',l,r,dep+.055,dep+.081,-.053,-.023,.88)
 # pillar foundations and tooled caps, under existing piers
 for i,p in enumerate(pier_positions()):
  t,w=pole(a,b) if i<=2 else (u,n)
  for j in range(5):
   half=.424+ur(-.006,.006)
   cube(K,'Haustein',p-half*t,p+half*t,-half,half,-.257-.245*j,-.015-.245*j,ur(.68,.87)*(1-.062*j))
  cube(K,'Haustein',p-.451*t,p+.451*t,-.451,.451,-.118,-.003,.85,True)
  cube(K,'Haustein',p-.465*t,p+.465*t,-.465,.465,-.064,-.029,.84)
 # the obtuse corner where the side wall meets the first pier
 for p in [a,b,e]:
  cube(K,'Fuge',p-u*.25,p+u*.25,-.25,.25,-1.3,-.03,.82)
def stair():
 global steps,cheeks
 steps=[];cheeks=[]
 # Five rises, an upper landing and four projecting treads. Continuous recessed backing.
 cube(K,'Fuge',at(-1.535,-.11),at(1.535,-.11),.002,.563,-1.23,.009,.97)
 for j in range(5):
  far=.46+.33*j;near=far-(.46 if j==0 else .33)
  y=.035-.168*j;w=1.531
  # Single riser and independent, slightly overhanging stone treads.
  cube(K,'Haustein',at(-w,near-.006),at(w,near-.006),0.,far-near-.018,-1.135,y-.067,.62)
  cuts=([-w,-.34,.68,w] if j%2==0 else [-w,-.69,.314,w])
  for x0,x1 in zip(cuts,cuts[1:]):
   L=x0+.002;H=x1-.002;co=ur(.82,.97)
   prof=[(near-.002,y-.072),(far-.012,y-.072),(far,y-.057),(far,y-.009),(far-.009,y),(near-.002,y)]
   if j==0:prof=[(max(.0003,x),z)for x,z in prof]
   left=[r3(at(L,x),z)for x,z in prof];right=[r3(at(H,x),z)for x,z in prof]
   for k in range(len(prof)):
    K.face('Haustein',[right[k-1],right[k],left[k],left[k-1]],co*[.63,.66,.82,.9,1.,.98][k])
   K.face('Haustein',left,co*.69,-r3(u,0));K.face('Haustein',right,co*.69,r3(u,0))
  steps.append(dict(nr_von_oben=j+1,hoehe_lokal_m=round(y,3),hoehe_welt_m=round(pos+y,3),kantenabstand_m=round(far,3),vorderkante_xz_m=[at(-1.52,far),at(1.52,far)],mitte_xz_m=at(0,(near+far)/2)))
 for s in [-1,1]:
  centre=s*1.724
  def h(v):return .112-((v-o)@n-.46)*.495
  for j in range(4):
   st=.41+j*.34;stop=st+.34
   l=at(centre-.194,st);r=at(centre+.194,st)
   cube(K,'Bruchstein',l,r,0,.341,-1.152,lambda x:h(x)-.081,.66)
   cube(K,'Haustein',l-.023*u,r+.023*u,.002,.338,lambda x:h(x)-.102,h,.91,True)
  for j in range(3):
   cube(K,'Haustein',at(centre-.21,1.65),at(centre+.21,1.65),0,.323,-1.143+j*.214,-.938+j*.214,.78)
  cube(K,'Haustein',at(centre-.228,1.629),at(centre+.228,1.629),0,.365,-.535,-.426,.97,True)
  cheeks.append(rect(at(centre-.229,.4),at(centre+.229,.4),0,1.594))
# x, inner face of kerb, opposite street edge, footway height, inside edge against school
control=A([
 [-14,32.040286,40.14581,-1.020,29.54],[-11.84,31.72,40.03,-.83,29.424],[-11.70,31.69,40.02,-.817,26.15],[-9.5,31.20,39.86,-.633,25.89],
 [-8.12,30.96,39.78,-.575,25.89],[-4.5,30.66,39.64,-.63,26.36],[-.85,30.85,39.49,-.694,26.91],
 [2.4,32.04,39.60,-.761,28.22],[4,32.74,39.69,-.805,28.88],[6.5,33.82,39.84,-.805,29.88],
 [9.44,34.87,40.04,-.805,31.04],[12,35.42,40.21,-.864,32.08],[14.5,35.98,40.41,-.923,33.02],
 [16.21,36.16,40.79,-.968,33.70],[19.9,36.23,41.51,-.991,33.81],[22.22,36.32,42.33,-1.0,33.81],
 [25,36.67,43.64,-1.001,33.81],[28.5,37.40,45.10,-1.005,33.81],[32.5,38.44,46.90,-1.012,33.81],
 [36.5,39.73314,49.45895,-1.020,33.81]])
def lookup(x,k):return np.interp(x,control[:,0],control[:,k])
def curb(x):return lookup(x,1)
def walk(x):return lookup(x,3)
def walky(p):return walk(p[0])
def lay():
 # paving, 12 cm curb and darker water channel, continuous ruled surfaces
 for i in range(len(control)-1):
  x,z,z1,y,bk=control[i];X,Z,Z1,H,BK=control[i+1]
  L=X-x
  row=A([[x,bk],[X,BK],[X,Z],[x,z]])
  P.prism('Fuge',row,-1.39,lambda p:walky(p)-.022,.76)
  # evenly cut pavers in staggered rows. Each bay is planar and meets at a straight joint.
  rows=max(2,round(((z-bk)+(Z-BK))/1.08))
  def point(t,k):return A([x+t*L,(1-t)*(z+k*(bk-z))+t*(Z+k*(BK-Z))])
  for j in range(rows):
   N=max(2,round(L/.77))
   split=[0]+[(v+.5*(j%2))/N for v in range(1,N)]+[1]
   for s,r in zip(split,split[1:]):
    p=[point(s,j/rows),point(r,j/rows),point(r,(j+1)/rows),point(s,(j+1)/rows)]
    center=np.mean(p,axis=0);p=[center+.986*(v-center)for v in p]
    val=ur(.70,.94) *(.85 if j==rows-1 else 1)
    tonal=ur(-.04,.04)
    P.prism('Platten',p,lambda pt:walky(pt)-.026,walky,val*A([1-tonal,1,1+tonal]))
  # Dressed curb and recessed double line of stone setts.
  for j in range(3):
   dz=[0,.194,.345][j];pw=[.195,.151,.146][j];lower=[0,.118,.123][j]
   N=max(1,round(L/(.94 if j==0 else .229)))
   for k in range(N):
    l=x+L*k/N+.003;r=x+L*(k+1)/N-.003
    quad=[[l,curb(l)+dz],[r,curb(r)+dz],[r,curb(r)+dz+pw],[l,curb(l)+dz+pw]]
    P.prism('Haustein' if j==0 else 'Basalt',quad,lambda p:walky(p)-.185,lambda p:walky(p)-lower,ur(.67,.97))
  P.prism('Fuge',[[x,z-.015],[X,Z-.015],[X,Z+.498],[x,z+.498]],-1.355,lambda p:walky(p)-.136,.67)
  # street strip is independent. At both ends it returns to the measured t000 surface.
  def sec(r,k):
   off=.485
   xx=x+r*L;zz=curb(xx)+off
   oy=strasse
   inner=walk(xx)-.11
   return r3([xx,zz+(lookup(xx,2)-zz)*k],inner*(1-k)+oy*k+math.sin(k*math.pi)*.059*min(1,(xx+14)/3.7,(36.5-xx)/4.0))
  for row in range(6):
   q=[sec(r,(row+k)/6)for r,k in [(0,0),(1,0),(1,1),(0,1)]]
   for ids in [(0,1,2),(0,2,3)]:F.face('Kopfstein',[q[ind]for ind in ids],.81 if row in [0,5] else .98,Y)
  bot0=sec(0,1);bot1=sec(1,1)
  F.face('Basalt',[bot0,bot1,bot1-Y*.22,bot0-Y*.22],.84,A([0.,0.,1.]))
  # Two segmented courses edging the opposite pavement
  for k in range(max(1,round(L/.945))):
   count=max(1,round(L/.945));l=x+L*k/count+.003;r=x+L*(k+1)/count-.003
   face=[[l,lookup(l,2)],[r,lookup(r,2)],[r,lookup(r,2)+.18],[l,lookup(l,2)+.18]]
   F.prism('Haustein',face,-1.355,lambda q:strasse+.110,.78)
 # Short return along the open gable of the court at the eastern pier.
 for i in [2,3]:
  xx,_,_,ht,z=control[i];xx1,_,_,ht1,z1=control[i+1]
  L=xx1-xx
  for k in range(10):
   def vertex(r,l):
    x=xx+r*L;rz=(1-r)*z+r*z1;ry=(1-r)*ht+r*ht1
    return r3([x,rz+.006-l*5.2],ry+(-1.020-ry)*l-.003)
   q=[vertex(r,(k+d)/10)for r,d in [(0,0),(1,0),(1,1),(0,1)]]
   for ids in [(0,1,2),(0,2,3)]:P.face('Platten',[q[j]for j in ids],.74,Y)
   for j,sgn in [(0,-1),(1,1)]:
    if (i==2 and j==0)or(i==3 and j==1):
     v1=q[j];v2=q[3-j]
     P.face('Fuge',[v1,v2,v2-Y*.56,v1-Y*.56],.68,A([sgn,0,0]))
 # drain grates
 for x in [-5.71,10.48,24.3,32.91]:
  def grill(l,r,d,e,h,co):
   l=x+l;r=x+r
   P.prism('Eisen',[[l,curb(l)+d],[r,curb(r)+d],[r,curb(r)+e],[l,curb(l)+e]],lambda a:walky(a)-.132,lambda a:walky(a)+h,co)
  grill(-.29,.29,.198,.49,-.108,.21)
  for k in range(12):
   t=-.275+k*.047;grill(t,t+.021,.206,.479,-.099,.99)
  for d in [.203,.39,.463]:grill(-.29,.29,d,d+.018,-.095,.92)
 # flank at SE end steps down to the original ground on the left return
 for x in [-14,36.5]:
  k=list(control[:,0]).index(x);q=control[k]
  P.face('Basalt',[r3([x,q[4]],-1.35),r3([x,q[4]],q[3]),r3([x,q[1]],q[3]),r3([x,q[1]],-1.35)],.79,A([np.sign(x),0,0]))
def siting():
 toe=at(0,1.78); walk_start=at(0,2.55)
 def area(coords):
  return {'lokal_xz_m':A(coords),'welt_xz_m':welt(coords)}
 def path(poly):return area(poly.exterior.coords)
 rails=[rect(a,b,-.29,.36),rect(b,c,-.29,.36),rect(d,e,-.29,.36)]
 for pt in pier_positions():rails.append(rect(pt-.47*u,pt+.47*u,-.47,.47))
 # Polygon for each collision shape. It leaves the opening and stair centre free.
 blocks=[path(body)]+[area(p) for p in rails+cheeks]+[area(rect(A([-11,6.82]),a,-.1,.2))]
 run=[walk_start,toe]+[v['mitte_xz_m'] for v in steps[::-1]]+[o,A([11.4,18.831696])]
 yy=[-.805,-.805]+[s['hoehe_lokal_m']for s in steps[::-1]]+[.035,.035]
 dump('hoehenprofil.json',dict(version=6,typ='Modellvorschlag, keine vermessenen Höhen von 1933',position_xyz_m=[575,pos,-85],rotation_y_rad=3.016580274820314,
  grundniveau_fahrbahn_welt_m=.015,gehsteig_bestand_welt_m=.125,hof_lokal_m=.035,hof_welt_m=1.18,tor_lokal_xz=o,tor_welt_xz=welt(o),normal_zum_kamp=n,querachse=u,
  gehsteig_am_antritt_welt_m=.34,hoehe_am_tor_m=.84,steigungen=5,steigung_m=.168,auftritt_m=.33,stufenbreite_m=3.04,podesttiefe_m=.46,
  stufen=steps,zugang_lokal_xzy_m=[[float(p[0]),float(p[1]),y]for p,y in zip(run,yy)],
  zugang_welt_xyz_m=[[welt(p)[0],round(y+pos,4),welt(p)[1]] for p,y in zip(run,yy)],
  gehweg_stationen_x_z_bord_z_gegen_y_gehweg_z_innen=control,stuetzkante=area([a,b,c,d,e]),
  boden=path(base),hof=path(hof),sperrflaechen=blocks,
  sperrhinweis='Torweg freihalten. Sperrflächen ergänzen die bestehenden Gebäude. Bäume, Sockel, Hofstufen und Wangen des Nebenausgangs gesondert beachten. Die Hofumgrenzung ist keine Sperre.',
  strassenkorridor=area([*[q[[0,4]]for q in control],*[q[[0,2]]+[0,.18]for q in control[::-1]]]),
  einbau='Alle Module gleicher Drehpunkt. Keine zusätzliche Hubverschiebung innerhalb der Gruppe. Flächen der Kachel t000 lokal ausschneiden und das Fußbodenprofil im Spiel übernehmen.'))
if __name__=='__main__':
 maps();foundation();wall();stair();lay();siting()
 for m in [K,B,P,F]:m.save()
