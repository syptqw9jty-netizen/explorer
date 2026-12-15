from scipy.optimize import least_squares
import numpy as np,json
pts=[]
for z,u in [(11.91,609),(16.,682),(21.64,777),(25.82,851)]:
 for y,v in [(2.55,603),(6.95,514),(11.35,420)]:pts.append((21.01,y,z,u,v))
for z,u in [(6.45,475),(31.20,1005)]:
 for y,v in [(11.35,381),(15.8,295)]:pts.append((15.99,y,z,u,v))
for x,y,z,u,v in [(21,0,9.3,559,656),(21,0,28.2,907,650),(16,0,9,533,668),(16,0,28.52,942,663),(16,17.64,9,528,256),(16,17.64,28.52,940,255),(21,14.16,18.86,730,373)]:pts.append((x,y,z,u,v))
pts=np.array(pts)
def project(q,xyz):
 cx,cy,cz,ax,ay,az,fx,fy=q
 x,y,z=xyz.T;d=np.cos(ax)*(x-cx)+np.sin(ax)*(z-cz);s=np.cos(ax)*(z-cz)-np.sin(ax)*(x-cx);h=np.cos(ay)*(y-cy)-np.sin(ay)*d;d=np.cos(ay)*d+np.sin(ay)*(y-cy)
 return np.array([740+fx*(s*np.cos(az)-h*np.sin(az))/d,412-fy*(h*np.cos(az)+s*np.sin(az))/d]).T
def res(q):return (project(q,pts[:,:3])-pts[:,3:]).ravel()
q=least_squares(res,[-9,4,19,0,.2,0,600,630]).x
print('fit',q,'rmse px',np.sqrt(np.mean(res(q)**2)))
def foot(u,v):
 return least_squares(lambda p:project(q,np.array([[p[0],0,p[1]]]))[0]-[u,v],[5.,18.5]).x
for u,v in [(686,726),(685,722),(685,730),(739,687),(735,684),(734,691)]:
 print((u,v),foot(u,v))
print('old',project(q,np.array([[1.62,0,18.86],[7.21,0,18.86]])))

