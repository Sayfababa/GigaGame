import numpy as np
from kern import *
HAUT,TUCH,TUCH2,LEDER,STAHL,HOLZ,STEIN,GLUT,HAAR,ERDE,LEINEN,GOLD=range(1,13);AUGE=13
V=lambda *a:np.array(a,float)
def mix(a,b,t):return a+(b-a)*t
def kopf(b,c,blick,neig=0,hut=None,bart=0,haar=HAAR):
    """c Mitte, blick Grad (0 = nach +x), neig Grad nach unten"""
    M=rot(0,0,0);y=np.radians(blick);n=np.radians(neig)
    f=V(np.cos(y)*np.cos(n),-np.sin(n),np.sin(y)*np.cos(n));s=V(-np.sin(y),0,np.cos(y));u=np.cross(s,f);u=u if u[1]>0 else -u
    P=lambda x,h,q=0:c+f*x+u*h+s*q
    b.neu();b.rk(P(-.015,.035),P(.0,.03),.098,.095,HAUT,.05);b.rk(P(.035,-.03),P(.05,-.085),.066,.046,HAUT,.05)
    b.rk(P(.085,.028),P(.124,-.024),.013,.019,HAUT,.022)
    for q in(-1,1):b.rk(P(.082,.04,q*.012),P(.072,.04,q*.054),.021,.018,HAUT,.018);b.rk(P(.07,-.02,q*.045),P(.03,-.015,q*.07),.02,.018,HAUT,.03);b.el(P(.0,-.005,q*.094),(.02,.032,.014),HAUT,.01)
    for q in(-1,1):b.el(P(.086,.014,q*.037),(.012,.0085,.0165),AUGE,0)
    for q in(-1,1):b.rk(P(.101,.043,q*.018),P(.084,.042,q*.056),.009,.006,haar,0)
    b.rk(P(.092,-.055,-.012),P(.092,-.055,.012),.0125,.0125,HAUT,.012)
    if bart:
        b.neu()
        for q in(-1,1):b.rk(P(.03,-.04,q*.066),P(.06,-.1,q*.03),.024,.034,haar,.03);b.rk(P(.1,-.043,0),P(.078,-.068,q*.04),.012,.012,haar,.012)
        b.rk(P(.07,-.095),P(.075,-.1-.09*bart),.042,.016,haar,.04);b.rk(P(.055,-.1,.02),P(.05,-.12-.06*bart,.025),.03,.012,haar,.03)
    if hut is None:
        b.neu();b.rk(P(-.03,.055),P(.005,.07),.103,.09,haar,.04);b.rk(P(-.06,.02),P(-.065,-.06),.075,.05,haar,.05)
        for q in(-1,1):b.rk(P(-.01,.06,q*.05),P(-.035,-.06,q*.084),.05,.025,haar,.03)
        for i in range(5):b.rk(P(.05,.1,-.05+i*.025),P(.082-abs(i-2)*.008,.068-.012*(i%2),-.062+i*.03),.03,.012,haar,.012)
    if hut=='helm':
        b.neu();b.el(P(-.005,.06),(.122,.1,.116),STAHL,0);b.zyl(P(-.005,.05),P(-.005,.068),.205,.125,STAHL,.02);b.rk(P(-.12,.09),P(.115,.09),.012,.012,STAHL,.01)
        b.neu();b.rk(P(-.03,.0),P(-.04,-.13),.112,.13,STAHL+20,.05)
    if hut in('kapuze','gugel'):
        b.neu();b.rk(P(-.045,.05),P(-.03,-.05),.118,.105,TUCH2,.05);b.rk(P(-.1,.08),P(-.2,.02),.07,.02,TUCH2,.07);b.rk(P(-.03,-.06),P(-.05,-.15),.1,.12,TUCH2,.06)
        for q in(-1,1):b.rk(P(.03,.1,q*.05),P(.035,-.05,q*.092),.03,.026,TUCH2,.03)
        b.rk(P(.03,.115,-.05),P(.03,.115,.05),.028,.028,TUCH2,.03)
def hand(b,h,ri,quer,m=HAUT):
    """Faust um einen Stiel: quer = Stielrichtung"""
    q=quer/np.linalg.norm(quer);ri=ri/np.linalg.norm(ri);v=np.cross(q,ri);v/=np.linalg.norm(v)+1e-9
    b.neu();b.el(h-ri*.005,(.042,.042,.042),m,.02)
    for i in range(4):
        c=h+q*(i-1.5)*.021+v*.012;b.rk(c+ri*.034+v*.012,c+ri*.02+v*.036,.0125,.012,m,.006)
    b.rk(h-q*.03+ri*.01,h-q*.035+ri*.04+v*.02,.014,.011,m,.012)
def arm(b,s,e,h,m,quer,nackt=0,dick=1,handm=HAUT):
    b.neu();b.rk(s,mix(s,e,.45),.078*dick,.066*dick,m,.05);b.rk(mix(s,e,.4),e,.066*dick,.052*dick,m,.05);u=mix(e,h,.35)
    if nackt:b.rk(mix(s,e,.7),mix(s,e,.96),.068*dick,.07*dick,m,.02);b.neu();b.rk(e,u,.05*dick,.054*dick,HAUT,.04);b.rk(u,h,.052*dick,.03,HAUT,.04)
    else:b.rk(e,u,.056*dick,.058*dick,m,.05);b.rk(u,mix(e,h,.86),.056*dick,.043,m,.05)
    b.neu();b.rk(mix(e,h,.8),h,.031,.034,handm,.02);hand(b,h,h-e,quer,handm)
def bein(b,h,k,f,ri,m=LEDER,sm=LEDER):
    b.neu();b.rk(h,k,.095,.064,m,.05);b.rk(k,mix(k,f,.35),.062,.06,m,.05);b.rk(mix(k,f,.35),f+V(0,.05,0),.06,.042,m,.05)
    b.neu();r=V(*ri);b.rk(f+V(0,.05,0),f+V(0,.2,0),.052,.062,sm,.03);b.rk(f-r*.04+V(0,.035,0),f+r*.15+V(0,.022,0),.045,.032,sm,.04)
def flamme(b,p,s=1,n=5,seed=1):
    r=np.random.default_rng(seed)
    for i in range(n):
        b.neu();a=p+V((i-(n-1)/2)*.055*s,0,r.random()*.05*s);h=(.18+.2*r.random()*(1-abs(i-(n-1)/2)/n*1.4))*s;w=V((r.random()-.5)*.07*s,h*.55,0)
        e=a+V((r.random()-.5)*.16*s,h,0);c=a+w*1.0;b.rk(a,c,.036*s,.026*s,GLUT,.05);b.rk(c,mix(c,e,.6)+V(.03*s*(-1)**i,0,0),.026*s,.013*s,GLUT,.05);b.rk(mix(c,e,.6)+V(.03*s*(-1)**i,0,0),e,.013*s,.002,GLUT,.02)
