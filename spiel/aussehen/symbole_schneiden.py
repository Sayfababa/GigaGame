"""Schneidet Symbolboegen (4x4, Magenta) in einzelne quadratische Bilder."""
import cv2,numpy as np,sys
from PIL import Image
S={'i1.png':'A H L W horn reserve fahne schildwall zange flucht keil pfeile mauer0 mauer1 mauer2 turm','i4.png':'krone siegel buch fest ueben waage taube ringe truhe laterne kirche bauer ritter tor pest karren','i3.png':'eber mari kauf falke tapfer listig treu fromm gierig ehrgeizig jaehzornig milde raeuber bauen sieg niederlage','i2.png':'gold brot holz stein eisen einfluss laune w0 w1 w2 w3 hof dorf reich heer leute'}
alle=[]
for f,N in S.items():
    im=np.asarray(Image.open(f).convert('RGB')).astype(float);H,W=im.shape[:2];N=N.split()
    m=np.minimum(im[...,0],im[...,2])-im[...,1];a=1-np.clip((m-25)/205,0,1);a[a<.08]=0
    rgb=np.clip((im-(1-a[...,None])*np.array([255,0,255]))/np.maximum(a[...,None],.08),0,255);k=np.clip(np.minimum(rgb[...,0],rgb[...,2])-rgb[...,1]-6,0,None);rgb[...,0]-=k*.6;rgb[...,2]-=k
    d=cv2.distanceTransform((a>.5).astype('uint8'),cv2.DIST_L2,3);e=np.clip((3-d)/1.4,0,1)[...,None];rgb=rgb*(1-e)+np.array([58,30,14])*e
    o=np.dstack([rgb,a*255]).clip(0,255).astype('uint8');n,l,s,c=cv2.connectedComponentsWithStats((a>.3).astype('uint8'));G={}
    for i in range(1,n):
        if s[i,4]<150:continue
        G.setdefault(int(c[i][1]*4/H)*4+int(c[i][0]*4/W),[]).append(i)
    for q,nme in enumerate(N):
        z=np.isin(l,G[q]);ma=cv2.dilate(z.astype('uint8'),np.ones((5,5)));t=o.copy();t[...,3]=t[...,3]*ma;y,x=np.where(z);t=t[max(0,y.min()-2):y.max()+3,max(0,x.min()-2):x.max()+3]
        h,w=t.shape[:2];r=max(h,w);B=Image.new('RGBA',(r,r));B.paste(Image.fromarray(t),((r-w)//2,(r-h)//2));B=B.resize((128,128),Image.LANCZOS);B.save(f's_{nme}.webp',quality=82,alpha_quality=85);alle.append(B)
o=Image.new('RGBA',(8*132,len(S)*2*132+44),(233,210,170,255))
for i,b in enumerate(alle):o.alpha_composite(b,(i%8*132,i//8*132));o.alpha_composite(b.resize((30,30),Image.LANCZOS),(i*33,len(S)*2*132+7))
o.convert('RGB').save('s.png')
