"""Schneidet den Bogen mit Fenstern und Knoepfen (ui.png, Magenta) in Einzelteile."""
import cv2,numpy as np
from PIL import Image
im=np.asarray(Image.open('ui.png').convert('RGB')).astype(float);print(im.shape)
m=np.minimum(im[...,0],im[...,2])-im[...,1];a=1-np.clip((m-25)/205,0,1);a[a<.06]=0
rgb=(im-(1-a[...,None])*np.array([255,0,255]))/np.maximum(a[...,None],.06);rgb=np.clip(rgb,0,255)
# Rest-Rosa an den Kanten entfernen
lila=np.minimum(rgb[...,0],rgb[...,2])-rgb[...,1];k=np.clip(lila,0,None);rgb[...,0]-=k*.6;rgb[...,2]-=k
d=cv2.distanceTransform((a>.5).astype('uint8'),cv2.DIST_L2,3);e=np.clip((3.6-d)/1.4,0,1)[...,None];rgb=rgb*(1-e)+np.array([62,33,16])*e # Aussenkante braun
o=np.dstack([rgb,a*255]).clip(0,255).astype('uint8')
n,l,s,_=cv2.connectedComponentsWithStats((a>.5).astype('uint8'))
B=sorted([tuple(int(v) for v in s[i,:4]) for i in range(1,n) if s[i,4]>1500],key=lambda b:(b[1],b[0]));print(B)
N=['fenster','tafel','rot','dunkel','knopf','gruen','reiter','band','quadrat','rund','ranke']
B=[next(b for b in B if b[0]<60 and b[3]>500)]+[b for b in B if not(b[0]<60 and b[3]>500)]
iR=[i for i,b in enumerate(B) if abs(b[2]-b[3])<12]
for nme,(x,y,w,h) in zip(N,B):
    if nme in('quadrat','rund'):nme='rund' if x>500 else 'quadrat'
    t=o[y:y+h,x:x+w];Image.fromarray(t).save(f'w_{nme}.webp',quality=82,alpha_quality=90);print(nme,w,h)
g=o[250:580,60:460,:3];g=np.vstack([np.hstack([g,g[:,::-1]]),np.hstack([g[::-1],g[::-1,::-1]])]);Image.fromarray(g).resize((480,396),Image.LANCZOS).save('w_perg.webp',quality=62)
bg=np.full(o.shape[:2]+(3,),(90,110,90),float);A=a[...,None];Image.fromarray((o[...,:3]*A+bg*(1-A)).astype('uint8')).resize((683,1024)).save('w.png')
# Eckiger Rahmen: Mitte durchsichtig. Fenster: Ranken nur unten.
t=np.array(Image.open('w_quadrat.webp').convert('RGBA'));c=t[...,:3].astype(int);hell=((c[...,2]>125)&(c.sum(2)>530)&(c[...,0]-c[...,2]<110)).astype('uint8')
_,l,s,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(hell,cv2.MORPH_OPEN,np.ones((3,3))));z=(l==l[t.shape[0]//2,t.shape[1]//2]).astype('uint8');z=cv2.morphologyEx(z,cv2.MORPH_CLOSE,np.ones((9,9)));z=cv2.dilate(z,np.ones((3,3))).astype(float);z=cv2.GaussianBlur(z,(3,3),0)
t[...,3]=(t[...,3]*(1-z)).astype('uint8');Image.fromarray(t).save('w_quadrat.webp',quality=85,alpha_quality=90)
f=np.array(Image.open('w_fenster.webp').convert('RGBA'));f[22:192]=f[240:410];Image.fromarray(f).save('w_seite.webp',quality=80,alpha_quality=90)
