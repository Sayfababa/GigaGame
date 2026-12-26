# Aus dem Hauptordner starten. Braucht: numpy, opencv-python-headless, potracer
import cv2,numpy as np,potrace,json
from multiprocessing import get_context
cv2.setNumThreads(1)
im=cv2.imread('bilder/stil/vorlage_truppen.png')
# Wappenreste vorab entfernen: Lilie auf der Decke, Zeichen auf dem Schild
_m=np.zeros(im.shape[:2],np.uint8);cv2.ellipse(_m,(638,999),(13,14),0,0,360,255,-1);im=cv2.inpaint(im,_m,4,cv2.INPAINT_TELEA)
_c=lambda x,y:tuple(int(v) for v in np.median(im[y-2:y+3,x-2:x+3].reshape(-1,3),0))
cv2.fillPoly(im,[np.int32([(458,136),(477,134),(480,149),(463,150)])],_c(470,158));cv2.fillPoly(im,[np.int32([(481,132),(486,126),(490,126),(491,147),(484,147)])],_c(484,118))
S=5
X=[(78,265),(340,532),(600,808)];Y=[(34,262),(260,498),(486,714),(706,922),(910,1130)]
N=['schwert','bogen','speer','armbrust','pferd']
ov={'speer2':(340,458,532,714),'pferd1':(45,915,290,1125),'pferd2':(310,915,556,1125),'pferd3':(575,910,820,1132),'bogen1':(78,272,265,498),'bogen2':(338,258,532,498)}
EL=lambda n:cv2.getStructuringElement(2,(n,n))
def path(mask,ts,al=1.1,op=.35):
    d='';f=lambda p:f'{p.x:.1f} {p.y:.1f}'
    for c in potrace.Bitmap(~np.asarray(mask,bool)).trace(turdsize=ts,alphamax=al,opttolerance=op):
        d+='M'+f(c.start_point)
        for s in c.segments: d+=('L'+f(s.c)+'L'+f(s.end_point)) if s.is_corner else 'C'+f(s.c1)+' '+f(s.c2)+' '+f(s.end_point)
        d+='Z'
    return d
def comps(m,mn):
    k,l,s,_=cv2.connectedComponentsWithStats(m.astype(np.uint8));return np.isin(l,[i for i in range(1,k) if s[i,4]>mn])
def job(a):
    cv2.setNumThreads(1)
    n,(x0,y0,x1,y1)=a
    g=cv2.resize(im[y0:y1,x0:x1],None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC);h,w=g.shape[:2]
    lab=cv2.cvtColor(g,cv2.COLOR_BGR2LAB).astype(np.float32)
    e=np.zeros((h,w),bool);e[:25]=True;e[:,:25]=True;e[:,-25:]=True
    yy,xx=np.mgrid[0:h,0:w];A=np.stack([np.ones(e.sum()),xx[e]/w,yy[e]/h],1);C=lab[e];ok=np.ones(len(A),bool)
    for _ in range(4):
        k=np.linalg.lstsq(A[ok],C[ok],rcond=None)[0];ok=np.abs(C-A@k).sum(1)<16
    bg=(np.stack([np.ones((h,w)),xx/w,yy/h],2)@k).astype(np.float32)
    df=np.sqrt((((lab-bg)*np.float32([1,1.6,1.4]))**2).sum(2));L=lab[...,0]
    line=cv2.morphologyEx((L<112).astype(np.uint8),cv2.MORPH_CLOSE,EL(7))
    pad=cv2.copyMakeBorder(((df>58)|(line>0)).astype(np.uint8),2,2,2,2,cv2.BORDER_CONSTANT,value=0);cv2.floodFill(pad,None,(0,0),3)
    f=cv2.morphologyEx((pad!=3).astype(np.uint8)[2:-2,2:-2],cv2.MORPH_OPEN,np.ones((5,5)))
    k,l,s,_=cv2.connectedComponentsWithStats(f);fig=(l==1+s[1:,4].argmax()).astype(np.uint8)
    H=comps(cv2.morphologyEx(((df<25)&(L>bg[...,0]-14)&(fig>0)).astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5))),260)
    fig[cv2.dilate(H.astype(np.uint8),np.ones((5,5)))>0]=0
    m=g
    for _ in range(5):m=cv2.bilateralFilter(m,11,26,9)
    ml=cv2.cvtColor(m,cv2.COLOR_BGR2LAB).astype(np.float32);a_,b_=ml[...,1]-128,ml[...,2]-128
    # Stoff in Herrscherfarbe: Ziegelrot; dazu Gold auf Schilden
    red=(a_>26)&(a_>b_*.82)&(fig>0);red=comps(cv2.morphologyEx(red.astype(np.uint8),cv2.MORPH_OPEN,EL(5)),350)
    red=cv2.morphologyEx(red.astype(np.uint8),cv2.MORPH_CLOSE,EL(19 if n=='pferd3' else 11))>0
    gold=np.zeros_like(red)
    if n in('schwert2','schwert3'):
        gold=(b_>30)&(ml[...,0]>112)&(fig>0)&(xx>w*.55)&(yy<h*.8);gold=comps(cv2.morphologyEx(gold.astype(np.uint8),cv2.MORPH_OPEN,EL(5)),500)
        gold=(cv2.morphologyEx(gold.astype(np.uint8),cv2.MORPH_CLOSE,EL(9))>0)&~red
    team=(red|gold)&(fig>0)
    ins=(fig>0)&(L>70)&~team;sm=ml[ins];wt=np.float32([1,1.7,1.5]);cv2.setRNGSeed(3)
    sel=sm[np.random.default_rng(1).choice(len(sm),min(24000,len(sm)),False)]*wt;K=14
    _,_,cen=cv2.kmeans(sel,K,None,(3,40,.3),4,cv2.KMEANS_PP_CENTERS)
    lb=np.argmin((((ml*wt).reshape(-1,3)[:,None]-cen[None])**2).sum(2),1).reshape(h,w)
    lb=np.stack([cv2.GaussianBlur((lb==c).astype(np.float32),(0,0),2.4) for c in range(K)],2).argmax(2)
    col=cen/wt;order=np.argsort(-col[:,0])
    def hx(c,sat=1.12):
        c=c.copy();c[1:]=128+(c[1:]-128)*sat;b=cv2.cvtColor(np.uint8([[np.clip(c,0,255)]]),cv2.COLOR_LAB2BGR)[0,0];return '#%02x%02x%02x'%(b[2],b[1],b[0])
    P=lambda mk,fl,ts=45,x='':f'<path d="{path(mk,ts)}" fill="{fl}" fill-rule="evenodd"{x}/>' if mk.sum()>60 else ''
    o=P(fig>0,hx(col[order[K//2]]),20)
    for r,c in enumerate(order):o+=P(np.isin(lb,order[r:])&(fig>0),hx(col[c]))
    # Herrscherfarbe als eigene Schicht, Licht und Schatten farblos darüber
    ls=cv2.GaussianBlur(ml[...,0],(0,0),3)
    for mk,v in((red,'F1'),(gold,'F2')):
        if mk.sum()<60:continue
        big=(cv2.dilate(mk.astype(np.uint8),EL(5))>0)&(fig>0);q=np.percentile(ls[mk],[18,45,88])
        o+=P(big,v)+P(mk&(ls<q[1]),'#1c0e08',60,' opacity=".2"')+P(mk&(ls<q[0]),'#1c0e08',60,' opacity=".3"')+P(mk&(ls>q[2]),'#fff4dc',60,' opacity=".2"')
    loc=cv2.GaussianBlur(L,(0,0),9);ink=(((L<66)&~team)|(L<54)|((loc-L>17)&(L<np.where(team,78,104))))&(fig>0)
    edge=(fig>0)&(cv2.erode(fig,EL(9))==0)&(L<150)
    t=cv2.GaussianBlur((ink|edge).astype(np.float32),(0,0),1.3)>.46
    o+=P(t,'#2b1a10',22,' stroke="#2b1a10" stroke-width="1.6" stroke-linejoin="round"')
    ys,xs=np.where(fig>0);bx=[int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())]
    R=np.random.default_rng(len(n)+x0);cx=(bx[0]+bx[2])/2;ho='pferd' in n;by=bx[3]-(88 if ho else 62);rw=(bx[2]-bx[0])*(.47 if 'pferd' in n else .42)
    G=f'<ellipse cx="{cx:.0f}" cy="{by}" rx="{rw:.0f}" ry="{84 if ho else 56}" fill="#5c4024" opacity=".24"/>'
    for _ in range(18):
        x,y,l=R.uniform(cx-rw*1.15,cx+rw*1.05),by+R.uniform(-40,60),R.uniform(20,55);G+=f'<path d="M{x:.0f} {y:.0f}q{l/2:.0f} -7 {l:.0f} 0q{-l/2:.0f} 8 {-l:.0f} 0" fill="#6a4c2c" opacity="{R.uniform(.3,.6):.2f}"/>'
    for _ in range(9):
        x,y=R.uniform(cx-rw*1.1,cx+rw*1.1),by+R.uniform(-22,44)
        for j in range(4):G+=f'<path d="M{x+j*4:.0f} {y:.0f}q{R.uniform(-4,4):.0f} -10 {R.uniform(-10,10):.0f} -{R.uniform(14,27):.0f}" stroke="#4d3a20" stroke-width="2.4" fill="none" opacity=".75"/>'
    vb=[int(min(cx-rw*1.3,bx[0]-14)),bx[1]-14,0,bx[3]-bx[1]+44];vb[2]=int(max(cx+rw*1.3,bx[2]+14)-vb[0])
    flt='<filter id="w" x="-3%" y="-3%" width="106%" height="106%"><feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".035 .05" numOctaves="4" seed="9" result="m"/><feColorMatrix in="m" type="matrix" values="0 0 0 0 .16 0 0 0 0 .09 0 0 0 0 .04 0 1.1 0 0 -.5" result="k"/><feComposite in="k" in2="d" operator="in" result="f"/><feMerge><feMergeNode in="d"/><feMergeNode in="f"/></feMerge></filter>'
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}"><defs>{flt}</defs><g filter="url(#w)">{G}{o}</g></svg>'
    open(f'bilder/truppen/umfaerbbar/{n}.svg','w').write(svg);return n,len(svg)//1024,vb
if __name__=='__main__':
    J=[]
    for r,n in enumerate(N):
        for c in range(3):
            k=f'{n}{c+1}';J.append((k,ov.get(k,(X[c][0],Y[r][0],X[c][1],Y[r][1]))))
    with get_context("spawn").Pool(4) as p:R=p.map(job,J,1)
    print([r[:2] for r in R]);json.dump({n:v for n,_,v in R},open('bilder/truppen/masse.json','w'))
