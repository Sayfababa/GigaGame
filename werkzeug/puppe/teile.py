# Aus dem Hauptordner starten. Legt svg/ und teile.json an, danach back.js
import cv2,numpy as np,potrace,json,os
im=cv2.imread('bilder/stil/vorlage_truppen.png')
X0,Y0,W,H,S=100,40,140,222,5
src=cv2.resize(im[Y0:Y0+H,X0:X0+W],None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC);h,w=src.shape[:2]
EL=lambda n:cv2.getStructuringElement(2,(n,n))
P=lambda pts:np.int32([[(x-X0)*S,(y-Y0)*S] for x,y in pts])
def curve(pts,closed=True,n=10):
    p=np.float32(pts);k=len(p);o=[]
    for i in range(k if closed else k-1):
        a,b,c,d=(p[(i+j)%k] if closed else p[min(max(i+j,0),k-1)] for j in(-1,0,1,2))
        for t in np.linspace(0,1,n,endpoint=False):o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not closed:o.append(p[-1])
    return [tuple(q) for q in o]
def poly(pts,smooth=True):
    m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[P(curve(pts) if smooth else pts)],1);return m>0
lab0=cv2.cvtColor(src,cv2.COLOR_BGR2LAB).astype(np.float32)
bgc=np.median(np.concatenate([lab0[:60,:60].reshape(-1,3),lab0[:80,-80:].reshape(-1,3),lab0[300:500,:20].reshape(-1,3)]),0)
df=np.sqrt((((lab0-bgc)*[1,1.6,1.4])**2).sum(2))
wt=np.float32([1,1.7,1.5])
# echter Hintergrund: nur was von außen erreichbar ist
_k,_l=cv2.connectedComponents((cv2.morphologyEx((df<=30).astype(np.uint8),cv2.MORPH_OPEN,EL(5))),connectivity=4)
_s={int(_l[int((y-Y0)*S),int((x-X0)*S)]) for x,y in[(103,60),(230,60),(103,130),(236,190),(200,215),(136,146),(158,212),(187,148),(195,185)]}-{0}
bg=np.isin(_l,list(_s));bg=cv2.dilate(bg.astype(np.uint8),EL(3))>0
def smooth(g):
    for _ in range(5):g=cv2.bilateralFilter(g,11,26,9)
    return cv2.cvtColor(g,cv2.COLOR_BGR2LAB).astype(np.float32)
body=poly([(143,86),(150,55),(168,50),(192,72),(190,95),(236,100),(234,180),(195,190),(222,212),(192,205),(207,245),(170,240),(170,195),(150,196),(138,254),(116,252),(122,190),(108,160),(112,120),(130,96)])&(df>30)
ml0=smooth(src);sm=ml0[body&(lab0[...,0]>70)];cv2.setRNGSeed(3)
_,_,cen=cv2.kmeans(sm[np.random.default_rng(1).choice(len(sm),24000,False)]*wt,16,None,(3,40,.3),4,cv2.KMEANS_PP_CENTERS)
col=cen/wt;order=np.argsort(-col[:,0])
def path(mask,ts):
    d='';f=lambda p:f'{p.x:.1f} {p.y:.1f}'
    for c in potrace.Bitmap(~np.asarray(mask,bool)).trace(turdsize=ts,alphamax=1.1,opttolerance=.35):
        d+='M'+f(c.start_point)
        for s in c.segments:d+=('L'+f(s.c)+'L'+f(s.end_point)) if s.is_corner else 'C'+f(s.c1)+' '+f(s.c2)+' '+f(s.end_point)
        d+='Z'
    return d
def hx(c):
    c=c.copy();c[1:]=128+(c[1:]-128)*1.12;b=cv2.cvtColor(np.uint8([[np.clip(c,0,255)]]),cv2.COLOR_LAB2BGR)[0,0];return '#%02x%02x%02x'%(b[2],b[1],b[0])
PT=lambda mk,fl,ts=45,x='':f'<path d="{path(mk,ts)}" fill="{fl}" fill-rule="evenodd"{x}/>' if mk.sum()>60 else ''
INK=(16,26,43)
class Part:
    def __init__(s,name,pts,smooth=True):
        s.n=name;s.g=src.copy();s.p=poly(pts,smooth);s.add=np.zeros((h,w),bool);s.no=np.zeros((h,w),bool)
    def fill(s,pts,c,sm=False):
        m=poly(pts,sm);s.g[m]=c;s.add|=m;return s
    def clone(s,pts,dx,dy,sm=False):          # Stoff von einer sichtbaren Stelle übernehmen
        m=poly(pts,sm);M=np.float32([[1,0,-dx*S],[0,1,-dy*S]]);s.g[m]=cv2.warpAffine(src,M,(w,h))[m];s.add|=m;return s
    def line(s,pts,c=INK,t=1.6,sm=True):
        cv2.polylines(s.g,[P(curve(pts,False) if sm else pts)],False,c,max(1,round(t*S)),cv2.LINE_AA);return s
    def out(s,peel=False):
        m=s.p&(~bg|s.add)
        lb0=cv2.cvtColor(s.g,cv2.COLOR_BGR2LAB)[...,0]
        if peel:   # von außen bis zur Tuschelinie abschälen
            wall=cv2.morphologyEx(((lb0<98)&s.p).astype(np.uint8),cv2.MORPH_CLOSE,EL(11));f=wall.copy();f=cv2.copyMakeBorder(f,1,1,1,1,cv2.BORDER_CONSTANT,value=0);cv2.floodFill(f,None,(0,0),2);m=(f[1:-1,1:-1]!=2)&s.p;m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5)));m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5)))
        k,l,st,_=cv2.connectedComponentsWithStats(m);m=np.isin(l,[i for i in range(1,k) if st[i,4]>500])
        lab=cv2.cvtColor(s.g,cv2.COLOR_BGR2LAB).astype(np.float32);L=lab[...,0];ml=smooth(s.g)
        lb=np.argmin((((ml*wt).reshape(-1,3)[:,None]-cen[None])**2).sum(2),1).reshape(h,w)
        lb=np.stack([cv2.GaussianBlur((lb==c).astype(np.float32),(0,0),2.4) for c in range(16)],2).argmax(2)
        o=PT(m,hx(col[order[8]]),20)
        for r,c in enumerate(order):o+=PT(np.isin(lb,order[r:])&m,hx(col[c]))
        loc=cv2.GaussianBlur(L,(0,0),9);ink=((L<58)|((loc-L>17)&(L<104)))&m
        near=cv2.dilate((bg&~s.add).astype(np.uint8),EL(11))>0
        edge=m&(cv2.erode(m.astype(np.uint8),EL(9))==0)&near
        t=cv2.GaussianBlur((ink|edge).astype(np.float32),(0,0),1.3)>.46
        o+=PT(t,'#2b1a10',22,' stroke="#2b1a10" stroke-width="1.6" stroke-linejoin="round"');write(s.n,o,m)
B={}
FL='<filter id="w" x="-6%" y="-6%" width="112%" height="112%"><feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="4" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".035 .05" numOctaves="4" seed="9" result="m"/><feColorMatrix in="m" type="matrix" values="0 0 0 0 .16 0 0 0 0 .09 0 0 0 0 .04 0 1.1 0 0 -.5" result="k"/><feComposite in="k" in2="d" operator="in" result="f"/><feMerge><feMergeNode in="d"/><feMergeNode in="f"/></feMerge></filter>'
def write(n,o,m=None,box=None):
    if box is None:
        ys,xs=np.where(m);box=[int(xs.min())-10,int(ys.min())-10,int(np.ptp(xs))+20,int(np.ptp(ys))+20]
    open(f'svg/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box[0]} {box[1]} {box[2]} {box[3]}" width="{box[2]}" height="{box[3]}"><defs>{FL}</defs><g filter="url(#w)">{o}</g></svg>')
    B[n]=[box[0]/S+X0,box[1]/S+Y0,box[2]/S,box[3]/S]
os.makedirs('svg',exist_ok=True)
at=lambda x,y:tuple(int(v) for v in np.median(src[int((y-Y0)*S)-6:int((y-Y0)*S)+7,int((x-X0)*S)-6:int((x-X0)*S)+7].reshape(-1,3),0))
cloth=at(166,130);cl2=at(157,125);dk=at(143,137);stripe=(70,110,145);hose=at(138,198);hose2=at(130,197);holz=(28,45,75)
# Kopf
Part('kopf',[(142,87),(147,76),(151,72),(150,60),(158,53),(168,52),(178,57),(183,66),(191,72),(190,77),(183,81),(182,92),(179,98),(172,102),(164,101),(156,97),(152,90),(151,87)]).out(True)
# Rumpf mit Rock: hinter Arm, Hand und Schwert ergänzt
r=Part('rumpf',[(150,86),(133,96),(130,103),(131,118),(134,132),(137,142),(138,148),(133,160),(129,170),(124,182),(130,188),(145,193),(163,195),(166,188),(170,188),(180,189),(194,184),(190,168),(186,152),(184,144),(187,132),(189,118),(189,104),(183,95),(178,92),(165,88)],False)
r.fill([(150,88),(133,97),(131,103),(132,118),(135,132),(138,143),(147,143),(149,120),(148,100),(153,92)],cl2)
r.fill([(131,103),(132,118),(135,132),(138,143),(143,144),(140,130),(137,112),(136,100)],dk)
for a in([(143,94),(146,110),(147,128),(148,143)],[(138,97),(141,112),(143,130),(145,142)]):r.line(a,stripe,.7)
r.fill([(152,86),(150,90),(156,98),(165,102),(174,102),(181,96),(180,88)],at(156,92))
r.line([(150,87),(141,93),(133,97),(131,103),(132,118),(135,132),(138,143)],t=1.7)
# Rockbahnen neu
r.fill([(139,152),(134,161),(130,171),(126,182),(131,187),(146,192),(162,194),(166,187),(168,176),(164,155)],cl2)
r.fill([(139,152),(134,161),(130,171),(126,182),(131,187),(137,189),(141,170),(145,153)],dk)
r.fill([(171,155),(170,176),(171,188),(181,188),(193,183),(190,170),(185,152)],cloth)
r.fill([(181,153),(184,170),(186,186),(193,183),(190,170),(185,152)],cl2)
for a in([(145,152),(141,170),(137,189)],[(150,152),(147,172),(145,191)],[(156,153),(154,174),(153,192)],[(162,155),(161,174),(160,193)],[(174,155),(176,172),(177,188)],[(179,153),(182,171),(184,187)],[(184,152),(188,170),(190,184)]):r.line(a,stripe,.75)
r.line([(139,150),(134,161),(130,171),(126,182),(131,187),(146,192),(162,194),(166,187),(168,178)],t=1.7)
r.line([(168,178),(171,188),(181,188),(193,183),(190,170),(186,152)],t=1.7);r.line([(169,156),(168,166),(168,180)],t=1.2)
r.line([(164,164),(169,166),(173,163)],t=1.4);r.line([(165,175),(169,176),(172,174)],t=1.4)
r.no|=False
g=src.copy();m=poly([(136,141),(150,145),(164,146),(166,144),(172,146),(185,142),(186,151),(176,153),(171,155),(162,155),(148,152),(137,150)],False);r.g[m]=g[m];r.add|=m
r.line([(137,142),(150,146),(163,148)],t=1.3);r.out()
# Schwertarm
o=Part('oberarm',[(130,97),(137,96),(144,101),(147,110),(146,119),(142,126),(137,131),(134,137),(127,140),(118,138),(114,133),(117,121),(124,108)])
o.fill([(117,130),(134,131),(133,137),(127,139),(119,137)],cl2,True);o.out()
u=Part('unterarm',[(114,130),(120,124),(128,124),(135,130),(134,135),(132.5,143),(132,151),(136,158),(135,166),(131,173),(122,172),(117,165),(118,158),(119,153),(115,140)])
u.fill([(118,157),(121,154),(131,154),(134,159),(133,167),(129,171),(123,170),(119,165)],at(126,160),True)
u.line([(118,155),(118,164),(122,171),(130,172),(134,166),(134,157)],t=1.5)
for x in(122,125.5,129):u.line([(x,165),(x+.5,171)],t=.8,sm=False)
u.fill([(119,128),(124,124),(130,125),(134,130),(130,133),(120,132)],cl2,True);u.line([(116,131),(121,125),(129,125),(135,131)],stripe,.8);u.out()
# Schwert mit ganzem Griff
s=Part('schwert',[(108,158),(112,153),(119,156),(131,163),(137,155),(142,154),(145,158),(142,164),(160,172),(180,182),(200,192),(214,201),(222,210),(218,212),(205,208),(185,199),(165,189),(150,181),(138,176),(134,182),(128,182),(129,174),(118,165),(112,165)],False)
s.fill([(116,157),(134,165),(131,171),(114,163)],at(113,159));s.line([(117,156.5),(134,165)],t=1.4,sm=False);s.line([(115,163.5),(131,171)],t=1.4,sm=False)
for i in range(4):s.line([(120+i*3.4,159+i*1.6),(118.5+i*3.4,164+i*1.6)],t=.8,sm=False)
# Klinge sauber neu gezogen
KL=[(138,164.5),(160,174.5),(180,183.5),(200,193),(212,200.5),(221,209.5),(210,208),(196,203),(178,195),(158,185.5),(134.5,174)]
g0=s.p.copy();s.p=(poly([(108,158),(112,153),(119,156),(131,162),(137,155),(142,154),(145,158),(139,169),(134,182),(128,182),(128.5,174),(118,165),(112,165)],False))|poly(KL,False)
s.fill(KL,(150,158,160));s.fill([(138,164.5),(160,174.5),(180,183.5),(200,193),(212,200.5),(221,209.5),(200,200),(170,184),(137,168.5)],(228,236,238));s.line([(137,169),(170,184.5),(203,200.5)],(96,104,110),1)
s.line(KL+[KL[0]],t=1.7,sm=False);s.g[poly([(137,155),(142,154),(145,158),(139,169),(134,182),(128,182),(130,172)],False)]=src[poly([(137,155),(142,154),(145,158),(139,169),(134,182),(128,182),(130,172)],False)]
s.out()
# Beine
b=Part('schenkelA',[(131,168),(145,164),(158,168),(158,182),(152,194),(147,204),(143,213),(124,210),(127,196),(131,184)])
b.fill([(133,170),(145,166),(157,170),(157,182),(151,194),(131,192),(132,182)],hose,True);b.fill([(133,170),(138,168),(137,190),(130,192),(132,182)],hose2,True)
b.line([(131,192),(132,182),(133,170)],t=1.6);b.line([(157,170),(157,182),(150,196)],t=1.6);b.out()
Part('stiefelA',[(121,202),(124,202),(132,207),(142,208),(147,205),(147,212),(140,220),(136,230),(135,238),(139,247),(137,253),(127,255),(118,252),(117,243),(118,236),(116,232),(120,217),(119,210)],False).out(True)
c=Part('schenkelB',[(165,168),(177,164),(190,168),(192,186),(193,206),(190,211),(172,210),(171,199),(169,186)])
c.fill([(167,170),(177,166),(189,170),(191,186),(191.5,203),(173,203),(170,186)],hose,True);c.fill([(167,170),(172,168),(177,190),(177,203),(173,203),(170,186)],hose2,True)
c.line([(167,170),(170,187),(172,203)],t=1.6);c.line([(189,170),(191,187),(191.5,204)],t=1.6);c.out()
Part('stiefelB',[(170,201),(173,202),(181,206),(192,202),(195,211),(191,216),(191,226),(200,231),(207,241),(203,245),(190,245),(180,240),(173,239),(172,232),(174,218),(169,213)],False).out(True)
# Schildarm mit Schild
d=Part('schildarm',[(177,94),(184,95),(191,104),(195,113),(200,104),(209,98),(220,103),(230,119),(234,140),(231,160),(222,174),(210,179),(198,174),(190,163),(186,150),(178,140),(176,120)],False)
d.fill([(178,96),(183,96),(188,102),(188,120),(187,140),(180,138),(177,120)],cl2);d.fill([(186,140),(190,146),(190,160),(186,152)],holz)
d.line([(178,97),(184,97),(190,105)],t=1.6);d.out()
# Schärpe: eigene Schicht in Herrscherfarbe
def V(p,c=False):
    q=curve(p,c);return 'M'+'L'.join(f'{(x-X0)*S:.1f} {(y-Y0)*S:.1f}' for x,y in q)+('Z' if c else '')
E=[(136,97),(143,92),(149,99),(158,113),(169,127),(181,138),(186,141),(184,150),(177,148),(163,136),(151,121),(142,108)]
Z1=[(180,145),(187,146),(190,156),(191,168),(188,175),(183,171),(180,174),(179,160)];Z2=[(178,145),(183,147),(181,157),(178,167),(172,168),(170,163),(174,154)]
K=[(177,142),(183,139),(189,142),(189,149),(183,152),(177,149)]
q='';sk='fill="none" stroke="#2b1a10" stroke-linecap="round" stroke-linejoin="round"'
for i,(e,sh,li) in enumerate([(Z2,[(176,146),(178,155),(173,168),(168,166),(172,152)],[[(180,149),(177,157),(174,166)]]),(Z1,[(185,146),(192,150),(193,176),(186,176),(187,160)],[[(183,151),(184,161),(183,169)],[(186,151),(188,162),(187,171)]]),(E,[(140,108),(151,117),(163,131),(178,143),(186,146),(184,152),(176,150),(161,137),(149,122)],[[(143,97),(152,111),(165,127),(180,141)],[(141,103),(150,115),(163,131),(172,139)]]),(K,[(183,141),(191,142),(190,152),(180,153),(184,148)],[[(180,143),(183,146),(182,150)]])]):
    q+=f'<clipPath id="k{i}"><path d="{V(e,True)}"/></clipPath><path d="{V(e,True)}" fill="F1"/><path d="{V(sh,True)}" fill="#1c0e08" opacity=".3" clip-path="url(#k{i})"/><g clip-path="url(#k{i})">'+''.join(f'<path d="{V(l)}" {sk} stroke-width="3.4" opacity=".7"/>' for l in li)+f'</g><path d="{V(e,True)}" {sk} stroke-width="7"/>'
write('schaerpe',q,box=[(132-X0)*S,(88-Y0)*S,64*S,92*S])
json.dump(B,open('teile.json','w'));print(B)
