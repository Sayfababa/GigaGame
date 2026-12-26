"""Vier Krieger aus den Karten freistellen, zerlegen, je Fuerst einfaerben; Wiesenboden und Beiwerk."""
import cv2,numpy as np,json
from PIL import Image
k=np.load('k.npy');W,H=242,370
def ln(M,p,w,v=1):
    p=np.array(p,np.int32)
    cv2.polylines(M,[p],False,v,w)
U={
'bogen':dict(r=(26,34,220,352),l=[([(130,44),(150,62),(166,85),(176,108),(182,132)],4),([(184,148),(184,165),(180,190),(172,212),(160,235),(153,255)],4),([(105,142),(208,131)],3),([(38,346),(50,335)],8),([(150,334),(176,340)],5),([(48,212),(66,262)],8),([(185,142),(190,148)],8)],
  t=[('bein1',[(60,262),(92,262),(88,290),(62,352),(24,352),(44,318)],(76,264)),('bein2',[(116,262),(146,262),(160,318),(186,336),(186,346),(142,342),(126,300)],(132,264))]),
'speer':dict(r=(14,74,226,338),l=[([(216,153),(178,174)],4),([(100,222),(84,232),(48,268)],4),([(22,294),(44,268)],5),([(110,95),(110,112),(108,126)],20),([(130,125),(145,132)],16),([(70,328),(96,326),(100,315)],8),([(196,316),(212,308),(210,298)],8),([(103,200),(92,225)],14)],
  t=[('bein1',[(100,250),(124,256),(120,290),(106,308),(106,338),(58,338),(62,322),(92,306)],(112,254)),('bein2',[(168,262),(198,256),(212,290),(226,308),(222,322),(184,322),(196,300),(178,282)],(182,262))]),
'schwert':dict(r=(22,88,220,336),l=[([(36,328),(56,320)],10),([(188,318),(212,328)],8)],
  t=[('arm',[(18,88),(40,88),(72,156),(100,136),(106,150),(104,184),(74,194),(70,204),(40,204),(34,170)],(103,152)),('bein1',[(66,244),(104,254),(84,290),(66,312),(66,338),(26,338),(30,322),(52,308)],(86,250)),('bein2',[(158,252),(184,248),(196,300),(200,312),(222,326),(220,338),(184,328),(182,308),(166,280)],(172,252))]),
'reiter':dict(r=(18,66,234,358),l=[([(43,264),(39,278),(42,300)],9),([(46,304),(54,314)],8),([(48,263),(70,264)],8),([(82,290),(72,322),(58,346)],9),([(166,300),(160,312),(142,330),(132,340)],7),([(190,290),(204,304),(208,328),(204,344),(196,350)],8),([(210,238),(220,262),(224,300)],8),([(36,150),(40,160)],5),([(110,286),(126,288)],5)],
  t=[('arm',[(42,66),(54,66),(98,108),(122,136),(122,154),(110,152),(78,128),(78,118)],(120,146)),('bein1',[(30,254),(78,254),(80,276),(56,280),(60,322),(46,322),(32,296)],(74,266)),('bein2',[(76,268),(102,272),(84,320),(68,356),(44,356),(50,336),(66,318)],(90,274)),('bein3',[(138,282),(174,296),(172,318),(146,346),(122,346),(126,330),(154,312),(150,298)],(158,292)),('bein4',[(180,286),(212,290),(218,330),(216,352),(188,356),(186,344),(202,328)],(196,290))])}
AUS={'speer':[(12,306),(12,290),(34,256),(74,220),(84,206),(92,170),(92,136),(86,118),(88,96),(106,72),(124,74),(136,110),(186,112),(206,134),(198,152),(216,140),(224,150),(188,184),(226,238),(222,258),(200,262),(216,284),(228,306),(222,326),(180,326),(182,312),(192,298),(172,270),(152,276),(132,262),(124,262),(122,290),(110,312),(112,340),(54,342),(56,326),(84,316),(90,292),(96,244),(80,242),(52,276),(28,304)],
'reiter':[(38,64),(56,64),(98,104),(112,122),(120,106),(140,98),(158,112),(158,136),(200,160),(224,172),(226,208),(196,220),(206,226),(222,240),(234,268),(234,314),(222,316),(220,352),(182,356),(182,342),(200,328),(196,308),(178,300),(174,320),(146,348),(118,348),(122,328),(152,310),(142,292),(106,292),(94,284),(86,320),(70,358),(38,358),(42,338),(66,314),(74,286),(62,276),(50,274),(48,294),(62,308),(58,326),(46,322),(28,300),(28,258),(40,250),(62,250),(56,222),(40,218),(18,214),(14,196),(28,164),(28,146),(50,140),(66,146),(100,162),(110,154),(74,132),(68,118)]}
LOCH={'speer':[[(120,184),(130,192),(122,204),(104,214),(116,196)],[(170,152),(182,160),(176,172),(168,164)]],'reiter':[[(46,214),(66,200),(64,220),(50,222)],[(84,288),(100,286),(94,300)]]}
FB={'falke':(5,1.0,1.0),'eber':(44,.5,.72),'mari':(108,.8,.88),'kauf':(20,1.25,1.25),'schar':(110,.18,.62),'raeuber':(13,.75,.78)}
tuch={'bogen':[(80,150,16)],'speer':[(12,24,105)],'schwert':[(0,9,120),(172,180,120)],'reiter':[(80,150,16)]}
WO={'bogen':[(64,150),(130,150),(182,140),(182,150),(140,170),(140,190),(122,196),(150,262),(108,282),(60,262),(78,205),(52,175)],'reiter':[(116,152),(136,148),(140,190),(160,200),(166,212),(204,226),(224,292),(150,298),(116,222),(112,200),(114,170)]}
teile={}
for i,(n,u) in enumerate(U.items()):
    c=k[i];M=np.full((H,W),cv2.GC_BGD,np.uint8);x0,y0,x1,y1=u['r'];M[y0:y1,x0:x1]=cv2.GC_PR_FGD
    hv=cv2.cvtColor(c,cv2.COLOR_BGR2HSV);hu,sa,va=[hv[...,j].astype(int) for j in range(3)]
    sky=(va>195)&(sa<85)&(hu>10)&(hu<28)
    if n!='reiter':M[cv2.erode(sky.astype('uint8'),np.ones((3,3)))>0]=cv2.GC_BGD
    # Wiese und Laub: gelbgruen
    gr=((hu>21)&(hu<48)&(sa>55)).astype('uint8')
    if 1:M[(cv2.erode(gr,np.ones((3,3)))>0)&(M==cv2.GC_PR_FGD)]=cv2.GC_PR_BGD
    if n in AUS:
        Z=np.zeros((H,W),np.uint8);cv2.fillPoly(Z,[np.array(AUS[n],np.int32)],1)
        for q in LOCH[n]:cv2.fillPoly(Z,[np.array(q,np.int32)],0)
        M[Z==0]=0
    L=np.zeros((H,W),np.uint8)
    for p,w in u['l']:ln(L,p,w)
    M[L>0]=cv2.GC_FGD;b=np.zeros((1,65));f=np.zeros((1,65));cv2.grabCut(c,M,None,b,f,7,cv2.GC_INIT_WITH_MASK)
    a=((M==1)|(M==3)).astype('uint8');nn,l,s,_=cv2.connectedComponentsWithStats(a);a=np.isin(l,[j for j in range(1,nn) if s[j,4]>90]).astype('uint8')
    a=cv2.GaussianBlur(a.astype(np.float32),(3,3),0);a=np.clip((a-.25)/.6,0,1)
    if n=='bogen':
        c=c.copy();S=np.zeros((H,W),np.uint8);cv2.line(S,(131,52),(108,148),255,1,cv2.LINE_AA);cv2.line(S,(108,148),(155,238),255,1,cv2.LINE_AA);v=(S/255.)*(1-a);c=np.where((v>.05)[...,None],(70,85,100),c).astype('uint8');a=np.maximum(a,v)
    teile[n]=(c,a)
prev=[];atl={};bl={}
for fn,(h0,sf,vf) in FB.items():
    row=[]
    for n,(c,a) in teile.items():
        hv=cv2.cvtColor(c,cv2.COLOR_BGR2HSV).astype(np.float32);m=np.zeros((H,W),np.float32)
        for lo,hi,s0 in tuch[n]:m=np.maximum(m,((hv[...,0]>=lo)&(hv[...,0]<=hi)&(hv[...,1]>s0)).astype(np.float32))
        if n=='speer':Z=np.zeros((H,W),np.float32);cv2.fillPoly(Z,[np.array([(100,132),(150,112),(176,170),(226,240),(210,262),(150,272),(140,200),(122,190),(126,150)],np.int32)],1);m*=Z
        rot=((hv[...,0]<=9)|(hv[...,0]>=172))&(hv[...,1]>135)
        if n in WO:Z=np.zeros((H,W),np.float32);cv2.fillPoly(Z,[np.array(WO[n],np.int32)],1);m*=Z
        m=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3))),(3,3),0)[...,None];q=hv.copy();q[...,0]=h0;base={'bogen':1.5,'speer':1.0,'schwert':1.0,'reiter':1.6}[n];vb={'bogen':1.45,'speer':.82,'schwert':.95,'reiter':1.4}[n]
        q[...,1]=np.clip((hv[...,1]*base if n in('speer','schwert') else 105+hv[...,1]*.75)*sf,0,235);q[...,2]=np.clip(hv[...,2]*vf*vb,0,245)
        o=cv2.cvtColor(q.astype('uint8'),cv2.COLOR_HSV2BGR)*m+c*(1-m)
        if n in WO and fn!='falke':
            g=cv2.GaussianBlur(rot.astype(np.float32),(3,3),0)[...,None];q=hv.copy();q[...,0]=h0;q[...,1]=np.clip(q[...,1]*sf*.9,0,235);q[...,2]=np.clip(q[...,2]*vf*.8,0,245);o=cv2.cvtColor(q.astype('uint8'),cv2.COLOR_HSV2BGR)*g+o*(1-g)
        if n=='speer': # Aermel und Beine leinen
            g=((hv[...,0]>26)&(hv[...,0]<60)&(hv[...,1]>50)).astype(np.float32)[...,None];q=hv.copy();q[...,0]=17;q[...,1]*=.55;q[...,2]=np.clip(q[...,2]*1.25,0,235);o=cv2.cvtColor(q.astype('uint8'),cv2.COLOR_HSV2BGR)*g+o*(1-g)
        row.append((n,np.dstack([o,a*255]).clip(0,255).astype('uint8')))
    # Bogen je Farbe: Teile
    stk=[];
    for n,o in row:
        rest=o.copy()
        for tn,p,pv in U[n]['t']:
            Z=np.zeros((H,W),np.uint8);cv2.fillPoly(Z,[np.array(p,np.int32)],1);t=o.copy();t[Z==0]=0;stk.append((n+'_'+tn,t,pv));rest[Z>0]=0
        stk.append((n+'_leib',rest,(W//2,250)))
    x=y=z=0;B=Image.new('RGBA',(620,640));bl={}
    for nm,t,pv in sorted(stk,key=lambda e:-np.ptp(np.where(e[1][...,3]>8)[0])):
        yy,xx=np.where(t[...,3]>8);x0,x1,y0,y1=xx.min(),xx.max()+1,yy.min(),yy.max()+1
        if x+x1-x0>620:x=0;y+=z+1;z=0
        B.paste(Image.fromarray(cv2.cvtColor(t[y0:y1,x0:x1],cv2.COLOR_BGRA2RGBA)),(x,y));bl[nm]=[int(v) for v in (x,y,x1-x0,y1-y0,x0,y0,pv[0],pv[1])];x+=x1-x0+1;z=max(z,y1-y0)
    hh=y+z;B=B.crop((0,0,620,hh));B.save(f'k_{fn}.webp',quality=80,alpha_quality=80)
    bg=np.full((H,W,3),(95,155,170),np.uint8);prev.append(np.hstack([(o[...,:3]*(o[...,3:]/255.)+bg*(1-o[...,3:]/255.)).astype('uint8') for _,o in row]))
json.dump(bl,open('teile.json','w'));print(hh,len(bl))
# Wiese aus echten Kartenstuecken zusammenmalen
r=np.random.default_rng(3);GW,GH=460,340;G=np.zeros((GH,GW,3),np.float32);G[:]=(104,150,164)
box=[(1,16,206,60,26),(1,120,272,60,30),(2,92,285,60,40),(1,118,315,70,20),(2,18,272,36,40),(3,18,222,34,34)]
for _ in range(900):
    q,x,y,w,h=box[r.integers(len(box))];s=k[q][y:y+h,x:x+w].astype(np.float32);
    if r.random()<.5:s=s[:,::-1]
    s=s+(np.array([104,150,164])-s.mean((0,1)))*.75
    fx=np.minimum(np.linspace(0,1,w),np.linspace(1,0,w))*4;fy=np.minimum(np.linspace(0,1,h),np.linspace(1,0,h))*4;m=(np.clip(fx,0,1)[None]*np.clip(fy,0,1)[:,None])[...,None]
    X,Y=r.integers(0,GW),r.integers(0,GH);xs=(np.arange(w)+X)%GW;ys=(np.arange(h)+Y)%GH;G[np.ix_(ys,xs)]=G[np.ix_(ys,xs)]*(1-m)+s*m
cv2.imwrite('wiese.png',G.clip(0,255).astype('uint8'));Image.open('wiese.png').save('wiese.webp',quality=70)
# Beiwerk
bei={'baum':(3,(106,44,226,166)),'busch':(0,(170,178,227,286)),'kraut':(0,(14,280,44,332)),'gras':(1,(48,285,88,316)),'gras2':(1,(126,284,166,314))};bb=Image.new('RGBA',(320,125));x=0;bj={}
for n,(q,(x0,y0,x1,y1)) in bei.items():
    c=k[q];hv=cv2.cvtColor(c,cv2.COLOR_BGR2HSV).astype(int);b0=cv2.GaussianBlur(c,(0,0),1).astype(int)
    a=((hv[...,2]<158)|((hv[...,0]>24)&(hv[...,1]>72)&(hv[...,2]<176)&(hv[...,0]<60))).astype('uint8');Z=np.zeros_like(a);Z[y0:y1,x0:x1]=1
    if n=='baum':Z[:]=0;cv2.fillPoly(Z,[np.array([(106,92),(118,62),(150,46),(180,50),(204,82),(222,112),(222,122),(212,164),(186,164),(192,132),(160,112),(140,100)],np.int32)],1)
    a*=Z;a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((3,3)));nn,l,ss,_=cv2.connectedComponentsWithStats(a);a=np.isin(l,[j for j in range(1,nn) if ss[j,4]>(400 if n in('baum','busch') else 25)]).astype(np.float32);a=cv2.GaussianBlur(a,(3,3),0)
    o=np.dstack([c,a*255]).astype('uint8')[y0:y1,x0:x1];bb.paste(Image.fromarray(cv2.cvtColor(o,cv2.COLOR_BGRA2RGBA)),(x,0));bj[n]=[x,0,x1-x0,y1-y0];x+=x1-x0+1
bb.save('beiwerk.webp',quality=80);json.dump(bj,open('beiwerk.json','w'))
v=np.vstack([prev[0],prev[1],prev[2]]);g=cv2.imread('wiese.png');b2=cv2.cvtColor(np.array(Image.alpha_composite(Image.new('RGBA',bb.size,(178,160,98,255)),bb).convert('RGB')),cv2.COLOR_RGB2BGR)
E=np.zeros((v.shape[0],GW,3),np.uint8);E[:GH]=g;E[GH:GH+125,:320]=b2;at=Image.open('k_eber.webp');at=cv2.cvtColor(np.array(Image.alpha_composite(Image.new('RGBA',at.size,(178,160,98,255)),at).convert('RGB').resize((460,460*hh//620))),cv2.COLOR_RGB2BGR);E[480:480+at.shape[0]]=at
cv2.imwrite('z.png',np.hstack([v,E]))

# Ranken aus dem Rahmen, volle Karten
m=cv2.imread('rahmen_roh.png');hv=cv2.cvtColor(m,cv2.COLOR_BGR2HSV).astype(int);a=((hv[...,0]>27)&(hv[...,0]<75)&(hv[...,1]>50)&(hv[...,2]<170)).astype('uint8');a=cv2.dilate(a,np.ones((3,3)))
a[:9]=0;a[110:]=0;a[:,:9]=0;a[:,112:]=0;nn,l,ss,_=cv2.connectedComponentsWithStats(a);a=np.isin(l,[j for j in range(1,nn) if ss[j,4]>60]).astype(np.float32);a=cv2.GaussianBlur(a,(3,3),0)
o=np.dstack([m,a*255]).astype('uint8')[8:88,8:112];Image.fromarray(cv2.cvtColor(o,cv2.COLOR_BGRA2RGBA)).save('ranke.webp',quality=85)
N='bogen speer schwert reiter haus markt kirche kaserne holzf feld schmiede bruch grube speicher schenke spital'.split()
for i,n in enumerate(N):Image.fromarray(cv2.cvtColor(k[i],cv2.COLOR_BGR2RGB)).save(f'c_{n}.webp',quality=74)
cv2.imwrite('ra.png',np.hstack([(o[...,:3]*(o[...,3:]/255.)+np.array([140,190,216])*(1-o[...,3:]/255.)).astype('uint8')]))
