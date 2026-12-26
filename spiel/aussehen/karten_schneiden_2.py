"""Zweiter Kartenbogen: acht Karten, je 242x370."""
import cv2,numpy as np
from PIL import Image
im=cv2.imread('k2.png');g=im.min(2)<225
def runs(v,m):
    o=[];s=None
    for i,x in enumerate(list(v)+[False]):
        if x and s is None:s=i
        if not x and s is not None:
            if i-s>m:o.append((s,i))
            s=None
    return o
X=runs(g.mean(0)>.3,100);Y=runs(g.mean(1)>.3,100);assert len(X)==4 and len(Y)==2,(X,Y)
N='brunnen stall mauer turm bote bischof fuerstin koenig'.split();T=[]
for i,n in enumerate(N):
    (y0,y1),(x0,x1)=Y[i//4],X[i%4];c=cv2.cvtColor(cv2.resize(im[y0+1:y1-1,x0+1:x1-1],(242,370),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB)
    Image.fromarray(c).save(f'c_{n}.webp',quality=74);d=c.copy()
    for v in range(0,370,50):cv2.line(d,(0,v),(242,v),(0,90,255),1);cv2.putText(d,str(v),(1,v+11),0,.36,(200,0,0),1)
    for v in range(0,242,50):cv2.line(d,(v,0),(v,370),(0,90,255),1);cv2.putText(d,str(v),(v+1,368),0,.36,(200,0,0),1)
    T.append(d)
Image.fromarray(np.vstack([np.hstack(T[:4]),np.hstack(T[4:])])).resize((1452,1110)).save('k2z.png')
