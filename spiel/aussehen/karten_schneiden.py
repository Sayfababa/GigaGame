import cv2,numpy as np
im=cv2.imread('q.png');print(im.shape)
g=im.min(2)<225
def runs(v,m):
    o=[];s=None
    for i,x in enumerate(list(v)+[False]):
        if x and s is None:s=i
        if not x and s is not None:
            if i-s>m:o.append((s,i))
            s=None
    return o
X=runs(g.mean(0)>.3,100);Y=runs(g.mean(1)>.3,100);print(X,Y)
k=[];W,H=242,370
for y0,y1 in Y:
    for x0,x1 in X:k.append(cv2.resize(im[y0:y1,x0:x1],(W,H),interpolation=cv2.INTER_AREA if x1-x0>W else cv2.INTER_CUBIC))
np.save('k.npy',np.array(k))
m=np.median(np.array(k),0).astype('uint8');cv2.imwrite('rahmen_roh.png',m)
sd=np.array(k).astype(float).std(0).mean(2);cv2.imwrite('sd.png',np.clip(sd*4,0,255).astype('uint8'))
# Krieger freistellen
out=[]
for i,(x0,y0,x1,y1) in enumerate([(28,35,216,356),(60,72,226,350),(20,82,226,350),(24,60,228,360)]):
    c=k[i];M=np.full((H,W),cv2.GC_BGD,np.uint8);M[y0:y1,x0:x1]=cv2.GC_PR_FGD
    hsv=cv2.cvtColor(c,cv2.COLOR_BGR2HSV)
    b=np.zeros((1,65));f=np.zeros((1,65))
    # Himmel: heller Pergamentton sicher Hintergrund
    sky=(hsv[...,2]>195)&(hsv[...,1]<85)&(hsv[...,0]>10)&(hsv[...,0]<28)
    if i<3:M[cv2.erode(sky.astype('uint8'),np.ones((3,3)))>0]=cv2.GC_BGD
    cv2.grabCut(c,M,None,b,f,8,cv2.GC_INIT_WITH_MASK)
    a=((M==1)|(M==3)).astype('uint8')
    n,l,s,_=cv2.connectedComponentsWithStats(a);j=1+s[1:,4].argmax();a=(l==j).astype('uint8')*255
    o=np.dstack([c,a]);cv2.imwrite(f'u{i}.png',o);bg=np.full_like(c,(110,140,150));al=a[...,None]/255.;out.append((c*al+bg*(1-al)).astype('uint8'))
cv2.imwrite('z.png',cv2.resize(np.hstack(out+[m,cv2.cvtColor(np.clip(sd*4,0,255).astype('uint8'),cv2.COLOR_GRAY2BGR)]),None,fx=1.4,fy=1.4))
