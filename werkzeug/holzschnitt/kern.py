"""Holzschnitt im Feuerschein: Koerper formen, beleuchten, Licht in geschnittene Linien uebersetzen."""
import numpy as np, math
from numba import njit, prange
from PIL import Image, ImageFilter
# Zeile: 0 Typ,1-3 a,4-6 b,7 r1,8 r2,9 Material,10 Gruppe,11 k,12 Falten n,13 Falten Staerke,14-22 Drehmatrix
@njit(fastmath=True,cache=True)
def prim(q,x,y,z):
    t=q[0]
    if t==1:   # Kasten a Mitte, b halbe Kanten, r1 Rundung
        X=x-q[1];Y=y-q[2];Z=z-q[3]
        u=abs(q[14]*X+q[15]*Y+q[16]*Z)-q[4]+q[7];v=abs(q[17]*X+q[18]*Y+q[19]*Z)-q[5]+q[7];w=abs(q[20]*X+q[21]*Y+q[22]*Z)-q[6]+q[7]
        return math.sqrt(max(u,0)**2+max(v,0)**2+max(w,0)**2)+min(max(u,max(v,w)),0)-q[7]
    if t==2:   # Ellipsoid a Mitte, b Radien
        X=x-q[1];Y=y-q[2];Z=z-q[3]
        u=q[14]*X+q[15]*Y+q[16]*Z;v=q[17]*X+q[18]*Y+q[19]*Z;w=q[20]*X+q[21]*Y+q[22]*Z
        k0=math.sqrt((u/q[4])**2+(v/q[5])**2+(w/q[6])**2);k1=math.sqrt((u/q[4]**2)**2+(v/q[5]**2)**2+(w/q[6]**2)**2)+1e-9
        return k0*(k0-1)/k1
    if t==4:   # Satteldach a Mitte Traufe, b halbe Breite, Hoehe, halbe Laenge
        X=x-q[1];Y=y-q[2];Z=z-q[3]
        u=abs(q[14]*X+q[15]*Y+q[16]*Z);v=q[17]*X+q[18]*Y+q[19]*Z;w=abs(q[20]*X+q[21]*Y+q[22]*Z)
        return max(max(w-q[6],-v),(u*q[5]+v*q[4]-q[4]*q[5])/math.sqrt(q[4]**2+q[5]**2))
    bx=q[4]-q[1];by=q[5]-q[2];bz=q[6]-q[3];X=x-q[1];Y=y-q[2];Z=z-q[3]
    L2=bx*bx+by*by+bz*bz+1e-12;h=(X*bx+Y*by+Z*bz)/L2;hc=min(1.,max(0.,h))
    dx=X-bx*hc;dy=Y-by*hc;dz=Z-bz*hc
    r=q[7]+(q[8]-q[7])*hc
    if q[13]>0:
        an=math.atan2(dz,dx);r+=q[13]*hc*(math.sin(an*q[12]+q[10])+.5*math.sin(an*q[12]*1.7+2.+h*3))
    if t==0:return math.sqrt(dx*dx+dy*dy+dz*dz)-r
    L=math.sqrt(L2);px=X-bx*h;py=Y-by*h;pz=Z-bz*h   # 3 Kegelstumpf, flache Enden
    d=(math.sqrt(px*px+py*py+pz*pz)-r)*.93;e=(abs(h-.5)-.5)*L
    return min(max(d,e),0)+math.sqrt(max(d,0)**2+max(e,0)**2)
@njit(fastmath=True,cache=True)
def feld(S,G,x,y,z):
    best=1e9;mat=0.
    for g in range(G.shape[0]):   # Huellkugel je Gruppe: was weiter weg ist als der beste Treffer, wird uebersprungen
        X=x-G[g,0];Y=y-G[g,1];Z=z-G[g,2];w=best+G[g,3]
        if w>0 and X*X+Y*Y+Z*Z>w*w:continue
        cur=1e9;cm=0.
        for i in range(int(G[g,4]),int(G[g,5])):
            q=S[i];d=prim(q,x,y,z);k=q[11]
            if d<cur:cm=q[9]
            if k>0:
                h=max(k-abs(d-cur),0.)/k;cur=min(cur,d)-h*h*k*.25
            else:cur=min(cur,d)
        if cur<best:best=cur;mat=cm
    return best,mat
def huellen(S):
    G=[];i=0
    while i<len(S):
        j=i
        while j<len(S) and S[j,10]==S[i,10]:j+=1
        T=S[i:j];P=[];R=[]
        for q in T:
            if q[0] in(1,2,4):P.append(q[1:4]);R.append(np.linalg.norm(q[4:7])+.03)
            else:
                P+= [q[1:4],q[4:7]];R+=[max(q[7],q[8])*1.42+q[13]*2+.03]*2
        P=np.array(P);R=np.array(R);c=(P.min(0)+P.max(0))/2;G.append([*c,(np.linalg.norm(P-c,axis=1)+R).max()+T[:,11].max(),i,j]);i=j
    return np.array(G)
@njit(fastmath=True,cache=True)
def schatten(S,G,x,y,z,lx,ly,lz,mx):
    t=.03;r=1.
    for _ in range(38):
        d,_m=feld(S,G,x+lx*t,y+ly*t,z+lz*t)
        if d<.002:return 0.
        r=min(r,14*d/t);t+=min(max(d,.012),.4)
        if t>mx:break
    return r
@njit(parallel=True,fastmath=True,cache=True)
def strahl(S,G,W,H,cam,R,fov,LI):
    o=np.zeros((H,W,12),np.float32)
    for j in prange(H):
        for i in range(W):
            u=(i+.5-W/2)/H*fov;v=-(j+.5-H/2)/H*fov
            dx=R[0,0]*u+R[1,0]*v+R[2,0];dy=R[0,1]*u+R[1,1]*v+R[2,1];dz=R[0,2]*u+R[1,2]*v+R[2,2]
            n=1/math.sqrt(dx*dx+dy*dy+dz*dz);dx*=n;dy*=n;dz*=n
            t=.2;hit=False;m=0.
            for _ in range(130):
                d,m=feld(S,G,cam[0]+dx*t,cam[1]+dy*t,cam[2]+dz*t)
                if d<.0009*t*.35:hit=True;break
                t+=d*.88
                if t>40:break
            if not hit:o[j,i,0]=99;continue
            x=cam[0]+dx*t;y=cam[1]+dy*t;z=cam[2]+dz*t;e=.0018
            a=feld(S,G,x+e,y-e,z-e)[0];b=feld(S,G,x-e,y-e,z+e)[0];c=feld(S,G,x-e,y+e,z-e)[0];f=feld(S,G,x+e,y+e,z+e)[0]
            nx=a-b-c+f;ny=-a-b+c+f;nz=-a+b-c+f;n=1/math.sqrt(nx*nx+ny*ny+nz*nz+1e-18);nx*=n;ny*=n;nz*=n
            o[j,i,0]=t;o[j,i,1]=m;o[j,i,2]=nx;o[j,i,3]=ny;o[j,i,4]=nz;o[j,i,5]=x;o[j,i,6]=y;o[j,i,7]=z
            for l in range(LI.shape[0]):   # Punktlichter: x y z Staerke Reichweite
                X=LI[l,0]-x;Y=LI[l,1]-y;Z=LI[l,2]-z;D=math.sqrt(X*X+Y*Y+Z*Z);X/=D;Y/=D;Z/=D
                c=nx*X+ny*Y+nz*Z
                if c>0:o[j,i,8+l]=LI[l,3]*c*schatten(S,G,x+nx*.006,y+ny*.006,z+nz*.006,X,Y,Z,D-.05)/(1+(D/LI[l,4])**2)
            ao=0.
            for k in range(1,5):ao+=(k*.045-feld(S,G,x+nx*k*.045,y+ny*k*.045,z+nz*k*.045)[0])/2**k
            o[j,i,11]=max(0.,1-3.2*ao/.09*.35)
    return o
def rausch(H,W,z,s):
    r=np.random.default_rng(s);a=r.random((int(H/z)+3,int(W/z)+3)).astype(np.float32);return np.asarray(Image.fromarray(a).resize((W,H),3))-.5
def glatt(a,b,x):x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
class Bau:
    def __init__(s):s.z=[];s.g=0
    def neu(s):s.g+=1;return s
    def _(s,t,a,b,r1=0,r2=0,m=0,k=0,fn=0,fs=0,M=None):s.z.append([t,*a,*b,r1,r2,m,s.g,k,fn,fs,*(np.eye(3) if M is None else M).ravel()])
    def rk(s,a,b,r1,r2,m,k=.03,**o):s._(0,a,b,r1,r2,m,k,**o)
    def zyl(s,a,b,r1,r2,m,k=0,**o):s._(3,a,b,r1,r2,m,k,**o)
    def ka(s,c,h,m,r=.01,dreh=(0,0,0),k=0):s._(1,c,h,r,0,m,k,M=rot(*dreh))
    def dach(s,c,h,m,dreh=0):s._(4,c,h,0,0,m,0,M=rot(0,dreh,0))
    def el(s,c,r,m,k=.03,dreh=(0,0,0)):s._(2,c,r,0,0,m,k,M=rot(*dreh))
def rot(x,y,z):
    x,y,z=np.radians([x,y,z]);c,s=np.cos,np.sin
    return (np.array([[c(z),-s(z),0],[s(z),c(z),0],[0,0,1]])@np.array([[c(y),0,s(y)],[0,1,0],[-s(y),0,c(y)]])@np.array([[1,0,0],[0,c(x),-s(x)],[0,s(x),c(x)]])).T
def bild(b,W,H,cam,ziel,fov,licht,ss=2):
    S=np.array(b.z,np.float64);cam=np.array(cam,float);f=np.array(ziel,float)-cam;f/=np.linalg.norm(f);r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f)
    return strahl(S,huellen(S),W*ss,H*ss,cam,np.array([r,u,f]),fov,np.array(licht,float))
