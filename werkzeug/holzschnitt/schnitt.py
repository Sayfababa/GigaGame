from figuren import *
import sys,time
FARB={HAUT:(214,164,118),TUCH:(150,48,34),TUCH2:(82,92,104),LEDER:(120,82,50),STAHL:(150,160,166),HOLZ:(140,98,58),STEIN:(122,112,100),AUGE:(24,17,14),GLUT:(238,120,36),HAAR:(120,92,66),ERDE:(112,98,72),LEINEN:(206,190,156),GOLD:(204,150,60),STAHL+20:(128,136,142)}
WAND=.62
TINTE=np.array([19,15,14.]);
def schneiden(o,W,H,ss,wand=.62,warm=(1.18,1.0,.8),kalt=(.62,.78,1.),himmel=None,weg=0,dichte=1.,seed=3):
    h,w=H*ss,W*ss;t=o[...,0];m=o[...,1].astype(int);N=o[...,2:5];P=o[...,5:8];hit=t<90
    # Material-Relief
    roh=m;m=np.where(m==STEIN+20,STEIN,m);fein=(roh==STEIN+20)|(roh==STEIN+40);m=np.where(m==STEIN+40,STEIN,m);A=(o[...,8]+o[...,9]+o[...,10])*(.45+.55*o[...,11]);n1=rausch(h,w,26*ss,seed);n2=rausch(h,w,5*ss,seed+1);n3=rausch(h,w,1.6*ss,seed+2)
    L=A.copy()
    st=(m==STEIN)&(roh!=STEIN+20);bs=np.where(roh==STEIN+40,.5,1.);P0=P;P=P/bs[...,None];fy=P[...,1]/.17;re=np.floor(fy);fx=(np.where(abs(N[...,0])>.7,P[...,2],P[...,0]))/.36+re%2*.5+np.sin(re*5.1)*.17
    fu=np.minimum(np.abs(fy-np.round(fy))*.17,np.abs(fx-np.round(fx))*.36);zell=np.sin(np.floor(fx)*12.9+re*78.2)*43758.5;zell=zell-np.floor(zell)
    L=np.where(st,L*wand*(.72+.5*zell)*glatt(.004,.016,fu+n2*.008),L)
    P=P0;hz=m==HOLZ;L=np.where(hz,L*(.8+.45*np.sin((P[...,0]*.6+P[...,2])*60+np.sin(P[...,1]*7)*2)*.5+.1),L)
    ke=m==STAHL+20;L=np.where(ke,L*(.45+.9*(np.sin(P[...,1]*230)*np.sin((P[...,0]+P[...,2])*190+np.floor(P[...,1]*230/np.pi)*1.57)>-.1)),L)
    # Schnittlinien laufen um die Form
    qx=P[...,1]*.92+(N[...,0]*.05+N[...,2]*.03)+P[...,0]*.28;ph=qx*230*dichte+n1*3.2+n2*.5
    haar=m==HAAR;ph=np.where(haar,(P[...,0]*1.0-P[...,2]*.9+P[...,1]*.3)*330+n1*4,ph);v0=1
    tr=np.abs((ph/np.pi)%2-1)                      # 0..1 Dreieck
    v=np.clip(L,0,1.6)**.72;v=v*(1+n3*.1);
    lin=np.where((m==HAUT),v*1.5-.02,v*1.22-.13)
    lin=np.where(haar,np.minimum(lin,.5),lin);lin=np.where((m==TUCH)|(m==LEDER),np.minimum(lin,.86),lin);hell=glatt(-.13,.13,lin-tr*.92)
    ph2=(P[...,0]*.8-P[...,1]*.55+P[...,2]*.3)*200*dichte+n1*3;tr2=np.abs((ph2/np.pi)%2-1);hell=np.where(v<.5,np.minimum(hell,glatt(-.1,.1,v*2.3-tr2*.62)),hell)
    # Umriss: Tiefenspruenge und Knicke; gegen Licht ausgespart, sonst Tinte
    def spr(a,k):return np.maximum(np.maximum(abs(a-np.roll(a,k,0)),abs(a-np.roll(a,-k,0))),np.maximum(abs(a-np.roll(a,k,1)),abs(a-np.roll(a,-k,1))))
    k=max(1,round(ss*.6));td=np.where(hit,t,30);ka=np.maximum(glatt(.02,.05,spr(td,k)/np.maximum(td,1)*2.2),glatt(.75,1.25,sum(spr(N[...,i],k) for i in range(3))))
    ka=np.where((m!=np.roll(m,k,1))&hit,np.maximum(ka,.8),ka);hell=hell*(1-ka)
    F=np.zeros((h,w,3))
    for q,c in FARB.items():F[m==q]=c
    if weg:
        y=4.0-P[...,1];x0=np.clip(y,0,1.2)*.62*np.sin(y*2.5);br=.1+.05*np.clip(y,0,4);we=(m==ERDE)&(P[...,2]>-.6)&(P[...,2]<6)&(abs(P[...,0]-x0)<br+n2*.05);F[we]=(196,170,122);hell=np.where(we,np.maximum(hell,glatt(.05,.3,v)*.9),hell)
    wa=o[...,8:9];ks=o[...,9:10]+o[...,10:11]*.6;an=wa/(wa+ks+1e-3);ton=an*np.array(warm)+(1-an)*np.array(kalt)
    st2=np.floor(np.clip(v+n2*.12,0,1.25)/.32)*.32   # Farbe in drei Platten
    F=F*ton*(.5+.52*st2)[...,None]
    grund=TINTE+F*np.clip(.05+.2*v,0,.26)[...,None]
    B=grund*(1-hell[...,None])+F*hell[...,None]
    g=m==GLUT;fr=np.clip((N[...,2]*.5+.5),0,1);fr=np.clip(N[...,2],0,1)+n2*.35+np.where(tr>.72,-.22,0);B=np.where(g[...,None],np.where((fr>.8)[...,None],np.array([255,226,150.]),np.where((fr>.45)[...,None],np.array([244,160,58.]),np.array([206,74,26.]))),B)
    if himmel is not None:B=np.where(hit[...,None],B,himmel(h,w,n1,n2,n3))
    else:B=np.where(hit[...,None],B,TINTE)
    B=np.clip(B,0,255);im=Image.fromarray(B.astype(np.uint8)).resize((W,H),Image.LANCZOS)
    return im
def nacht(h,w,n1,n2,n3):
    Y,X=np.mgrid[0:h,0:w]/h;mx,my=(.36 if w/h<.5 else .44),(.2 if w/h<.5 else .17);d=np.hypot(X-mx,Y-my);r=d*400+n1*3.+n2*.3;l=np.clip(.44-d*.62+n1*.75,0,.8);tr=np.abs((r/np.pi)%2-1);c=glatt(-.1,.1,l-.06-tr*.95)[...,None]
    B=np.array([26,29,38.])*(1-c)+np.array([84,98,114.])*c;return np.where((d<.052)[...,None],np.array([224,212,176.])*(1+n2[...,None]*.16),B)
def schmied():
    b=Bau();b.neu();b.ka((0,-.05,0),(4,.05,4),STEIN);b.neu();b.ka((0,1.5,-1.05),(4,2.5,.1),STEIN)
    # Esse
    b.neu();b.ka((.98,.4,-.55),(.42,.42,.4),STEIN,.02);b.neu();b.ka((.98,1.95,-.6),(.46,.42,.4),STEIN,.02,k=0);b.neu();b.ka((1.38,1.2,-.6),(.07,.5,.4),STEIN);b.neu();b.ka((.62,1.2,-.72),(.06,.4,.2),STEIN)
    flamme(b,V(.98,.84,-.4),1.25,6,4)
    for i in range(14):
        r=np.random.default_rng(i);b.neu();b.el(V(.7+r.random()*.6,.83,-.6+r.random()*.42),(.055,.04,.05),LEDER if i%3 else GLUT,0)
    # Amboss
    b.neu();b.zyl((.5,0,.18),(.5,.52,.18),.2,.175,HOLZ);b.neu();b.ka((.5,.56,.18),(.13,.04,.09),STAHL,.01);b.ka((.5,.63,.18),(.07,.06,.055),STAHL,.01,k=.05);b.ka((.5,.72,.18),(.17,.045,.075),STAHL,.008,k=.03);b.zyl((.65,.735,.18),(.93,.75,.18),.055,.008,STAHL,.03)
    b.neu();b.ka((.52,.782,.18),(.2,.016,.024),GLUT,.006,dreh=(0,-14,0))
    # Mann: nach rechts gewandt, halb zum Betrachter
    hue=V(-.18,.98,.0);br=V(-.06,1.36,.04);sv=br+V(.09,.1,.21);sh=br+V(-.03,.12,-.2)
    b.neu();b.rk(hue,br,.165,.2,TUCH,.1);b.rk(sh+V(0,-.02,.05),sv+V(0,-.02,-.05),.1,.1,TUCH,.1);b.rk(br+V(.03,.08,0),br+V(.07,.2,.01),.09,.062,TUCH,.08)
    b.neu();b.zyl(hue+V(0,.03,0),V(-.2,.5,.02),.168,.27,TUCH,0,fn=9,fs=.03)
    b.neu();b.zyl(hue+V(0,-.02,0),hue+V(0,.045,0),.182,.18,LEDER)
    b.neu();b.rk(hue+V(.06,.28,.05),hue+V(.075,-.0,.04),.135,.13,LEDER,.06);b.rk(hue+V(.075,.0,.05),V(-.09,.42,.09),.13,.185,LEDER,.06,fn=5,fs=.014)
    bein(b,V(-.2,.8,-.1),V(-.27,.48,-.12),V(-.42,0,-.14),(.95,0,.2));bein(b,V(-.14,.8,.11),V(.02,.47,.15),V(-.02,0,.18),(.9,0,.4))
    # hinterer Arm mit Zange, vorderer hebt den Hammer
    zi=V(.22,.86,.12);arm(b,sh,V(.06,1.14,-.2),zi,TUCH,V(1,-.3,.1),1,1.05)
    b.neu();b.rk(zi-V(.1,-.03,0),V(.4,.8,.17),.012,.01,STAHL,0);b.rk(zi-V(.1,-.06,0),V(.42,.8,.18),.012,.01,STAHL,0)
    ha=V(-.12,1.92,.3);arm(b,sv,V(-.3,1.62,.36),ha,TUCH,V(.8,.5,0),1,1.12);ri=V(.9,.42,-.05);ri/=np.linalg.norm(ri)
    b.neu();b.rk(ha-ri*.14,ha+ri*.4,.017,.015,HOLZ,0);b.neu();b.ka(ha+ri*.4,(.055,.13,.055),STAHL,.012,dreh=(0,0,25))
    kopf(b,V(.09,1.67,.06),38,22,None,1.0)
    return b,((.55,1.42,4.3),(.27,1.13,0),.56),[(.85,1.08,.42,2.5,1.0),(-1.9,3.0,2.4,.62,4.),(.3,1.1,3.5,.13,4.)],None
def wacht():
    b=Bau();b.neu();b.ka((0,.25,.42),(3,.3,.16),STEIN,.015)
    for i in range(-3,4):b.neu();b.ka((i*.62+.16,.7,.42),(.19,.17,.17),STEIN,.02)
    b.neu();b.ka((0,-.1,-.6),(3,.1,1.),STEIN)
    # ferner Turm mit Feuer
    b.neu();b.zyl((2.9,-3,-9),(2.9,1.35,-9),.5,.42,STEIN);b.neu();b.zyl((2.9,1.35,-9),(2.9,1.62,-9),.52,.54,STEIN);flamme(b,V(2.9,1.62,-9),2.2,5,2)
    for x,y,r in((-3.2,-3.2,4.),(1.2,-4.1,4.6),(5,-3.3,4.2)):b.neu();b.el((x,y,-11),(r*1.4,r,2.5),ERDE,.5)
    hue=V(-.12,.98,-.1);br=V(-.12,1.36,-.08);sv=br+V(.16,.1,.13);sh=br+V(-.2,.1,-.05)
    b.neu();b.rk(hue,br,.17,.2,TUCH,.1);b.rk(sh+V(.05,-.02,0),sv+V(-.05,-.02,0),.1,.1,TUCH,.1);b.zyl(hue,V(-.12,.4,-.1),.17,.26,TUCH,.03,fn=8,fs=.03)
    b.neu();b.zyl(hue+V(0,-.02,0),hue+V(0,.04,0),.19,.188,LEDER);b.neu();b.ka(hue+V(.06,.01,.185),(.03,.032,.012),GOLD,.006)
    b.neu();b.rk(br+V(0,.16,0),br+V(-.01,.03,.0),.13,.235,STAHL+20,.05)
    # Mantel
    b.neu();b.rk(br+V(-.08,.1,-.1),V(-.3,.35,-.28),.2,.36,TUCH2,.05,fn=11,fs=.05);b.rk(br+V(-.17,.12,.06),V(-.42,.4,.06),.085,.15,TUCH2,.08,fn=7,fs=.03);b.rk(br+V(-.17,.15,.1),br+V(.16,.14,.14),.04,.04,TUCH2,.05)
    b.neu();b.el(br+V(.02,.13,.215),(.032,.032,.018),GOLD,0)
    h=V(.27,1.32,.2);arm(b,sv,V(.2,1.13,.16),h,STAHL+20,V(0,1,0),0,1.05,LEDER);arm(b,sh+V(.02,0,.1),V(-.26,1.1,.24),V(-.02,.98,.36),STAHL+20,V(1,0,0),0,1.,LEDER)
    b.neu();b.rk(V(.27,.2,.2),V(.27,1.98,.2),.0165,.0145,HOLZ,0);b.neu();b.zyl(V(.27,1.93,.2),V(.27,2.03,.2),.022,.016,STAHL);b.neu();b.el(V(.27,2.13,.2),(.042,.15,.014),STAHL,.015)
    b.neu();b.rk(V(.0,1.0,.36),V(-.2,.45,.3),.02,.02,LEDER,0);b.rk(V(-.09,.95,.4),V(.09,.95,.34),.014,.014,STAHL,0);b.neu();b.el(V(.03,1.06,.37),(.03,.03,.03),GOLD,0)
    kopf(b,br+V(.03,.34,.05),48,3,'helm',.8)
    return b,((.5,1.5,4.3),(.05,1.3,0),.52),[(1.5,1.55,1.5,2.3,1.5),(-2.2,3.4,-1.6,1.9,4.),(-1,2,3.5,.16,4.)],nacht
def burg():
    b=Bau();r=np.random.default_rng(5)
    def z(*a,**k):b.neu();b.zyl(*a,**k)
    # Berg in Absaetzen, Weg als helle Schlange
    b.neu();b.el((0,-1.0,-1.2),(3.0,5.3,2.6),ERDE);b.el((-1.6,-1.3,.2),(2.6,3.6,2.4),ERDE,.5);b.el((1.7,-1.6,.6),(2.6,3.2,2.4),ERDE,.5);b.el((0,-2.4,2.2),(4.4,2.9,2.6),ERDE,.5);b.ka((0,-1.6,3),(9,.6,8),ERDE,.2,k=.6)
    for i in range(22):a=i/22*2.6+.27;b.neu();b.ka((np.cos(a)*1.75*(1+.12*(i%3)),3.05+.35*np.sin(i*2.4),-1.0+np.sin(a)*1.25),(.2,.34+.12*(i%2),.16),STEIN+20,.03,dreh=(8*np.sin(i),i*37,14*np.sin(i*1.7)))
    for x,y,q in((-6.5,0,3.4),(6.8,0,3.0),(-3.6,-.6,3.6),(4,-.4,3.9)):b.neu();b.zyl((x,-2,-9),(x+.3,y+q,-9),3.4,.05,STEIN+20,0,fn=7,fs=.1)
    K=4.05
    def turm(x,zz,h,rad,dach=0,y0=K-.8,fenster=1):
        z((x,y0,zz),(x,K+h,zz),rad*1.08,rad,STEIN+40);z((x,K+h,zz),(x,K+h+.16,zz),rad*1.22,rad*1.24,STEIN+40)
        if dach:z((x,K+h+.16,zz),(x,K+h+.16+dach,zz),rad*1.42,.01,TUCH2);z((x,K+h+dach,zz),(x,K+h+dach+.5,zz),.012,.012,HOLZ);b.neu();b.ka((x+.17,K+h+dach+.5,zz),(.16,.075,.012),TUCH,.004,dreh=(0,0,-6))
        else:
            for i in range(8):a=i*np.pi/4+.2;b.neu();b.ka((x+np.cos(a)*rad*1.12,K+h+.23,zz+np.sin(a)*rad*1.12),(.055,.075,.055),STEIN+40,.006,dreh=(0,-np.degrees(a),0))
        if fenster:b.neu();b.ka((x+.02,K+h*.62,zz+rad),(.035,.085,.06),GLUT,.01)
    turm(-1.25,-.55,.75,.3);turm(1.25,-.55,.75,.3);turm(-.45,-1.4,1.75,.33,.95);turm(.75,-1.7,1.25,.27,.75);turm(-1.15,-2.1,1.2,.25,.6)
    for x0,x1 in((-1.0,-.28),(.28,1.0)):
        b.neu();b.ka(((x0+x1)/2,K-.2,-.5),((x1-x0)/2,.62,.12),STEIN+40)
        for i in range(4):b.neu();b.ka((x0+.09+i*.18,K+.47,-.42),(.055,.075,.05),STEIN+40,.006)
    for x in(-.3,.3):turm(x,-.42,.72,.17,0,K-.8,0)
    b.neu();b.ka((0,K+.28,-.45),(.2,.22,.12),STEIN+40);b.neu();b.ka((0,K-.17,-.36),(.13,.24,.05),GLUT,.02)
    def haus(x,y,zz,w=.3,l=.42,h=.26,dreh=20,wand=LEINEN,dach=HOLZ,licht=1,s=1.):
        w*=s;l*=s;h*=s;a=np.radians(dreh);c,q=np.cos(a),np.sin(a);O=lambda u,v,t:V(x+c*u+q*t,y+v,zz-q*u+c*t)
        b.neu();b.ka(O(0,h/2-.12,0),(w,h/2+.12,l),wand,.005,dreh=(0,dreh,0))
        for c0,d0,m0,l0 in((h,.0,wand,.97),(h+w*.09,.075,dach,1.13)):
            b.neu();b.dach(O(0,c0,0),(w*(1+d0*2.2),w*1.02,l*l0),m0,dreh) if d0==0 else None
        for e in(-1,1):
            A=np.radians(-e*46);D=rot(0,dreh,0);T_=np.array([[np.cos(A),np.sin(A),0],[-np.sin(A),np.cos(A),0],[0,0,1]]);b.neu();b._(1,O(e*w*.56,h+w*.5,0),(w*.82,.026*s,l*1.13),.004,0,dach,0,M=T_@D)
        for u in(-1,0,1):b.neu();b.ka(O(u*w*.95,h/2,l),(.014*s,h/2,.014),LEDER,.002,dreh=(0,dreh,0))
        b.neu();b.ka(O(0,h,l),(w,.014*s,.014),LEDER,.002,dreh=(0,dreh,0))
        if licht:b.neu();b.ka(O(w*.45,h*.52,l),(.05*s,.06*s,.018),GLUT,.004,dreh=(0,dreh,0))
        b.neu();b.ka(O(-w*.45,h*.36,l),(.06*s,h*.36,.016),LEDER,.004,dreh=(0,dreh,0))
    H=lambda x,zz:hoehe(b,x,zz)
    def hs(x,zz,**k):haus(x,H(x,zz),zz,**k)
    hs(-1.35,1.2,w=.34,l=.6,h=.36,dreh=52,dach=TUCH);hs(1.35,1.15,s=.85,dreh=-30,dach=TUCH)
    hs(1.25,2.1,s=.95,dreh=-24,dach=TUCH);hs(-1.75,2.5,s=.95,dreh=30);
    for x,zz,d in((-.75,3.2,20),(.1,3.55,-14),(1.0,3.35,30),(1.85,3.5,-28),(-1.75,3.95,40),(-.5,4.35,-18),(1.35,4.45,16)):hs(x,zz,s=.86+.2*r.random(),dreh=d)
    # Kirche
    x,zz=.2,2.5;y=H(x,zz);haus(x+.3,y,zz,w=.24,l=.42,h=.42,dreh=70,wand=STEIN+40,dach=TUCH2);b.neu();b.ka((x-.2,y+.42,zz+.1),(.15,.6,.15),STEIN+40,.01);z((x-.2,y+1.02,zz+.1),(x-.2,y+1.65,zz+.1),.23,.01,TUCH2);b.neu();b.ka((x-.2,y+.75,zz+.25),(.035,.09,.02),GLUT,.01)
    for i in range(13):
        for k in range(9):
            x=1.1+k*.17+i*.03;zz=5.0+i*.13;y=H(x,zz);b.neu();[b.rk(V(x,y-.02,zz),V(x+.05*np.cos(q),y+.2+.03*np.sin(q*3+k),zz+.04*np.sin(q)),.013,.017,GOLD,.01) for q in(0,1.6,3.1,4.7)]
    x,zz=-1.55,5.3;y=H(x,zz);z((x,y-.1,zz),(x,y+.75,zz),.26,.19,LEINEN);z((x,y+.75,zz),(x,y+1.08,zz),.24,.01,TUCH);b.neu();b.ka((x,y+.18,zz+.25),(.07,.17,.03),LEDER)
    for k in range(4):a=np.radians(32+90*k);d=V(np.cos(a),np.sin(a),0);b.neu();b.rk(V(x,y+.78,zz+.27),V(x,y+.78,zz+.27)+d*.72,.014,.01,HOLZ,0);b.neu();b.ka(V(x,y+.78,zz+.28)+d*.45+V(-d[1],d[0],0)*.07,(.26,.065,.006),LEINEN,.002,dreh=(0,0,32+90*k))
    # kahle Baeume, Zaun
    for i in range(20):
        x=(r.random()*2-1)*2.6;zz=.8+r.random()*4.2
        if abs(x)<.7 or zz>4.7:continue
        y=H(x,zz);h=.32+.2*r.random();b.neu();b.rk(V(x,y-.05,zz),V(x+.03,y+h,zz),.022,.01,LEDER,.02)
        for k in range(5):a=r.random()*6.3;u=y+h*(.4+.13*k);e=V(x+np.cos(a)*.15,u+.15,zz+np.sin(a)*.1);b.rk(V(x+.02,u,zz),e,.011,.005,LEDER,.01)
    flamme(b,V(-1.25,K+1.0,-.55),.55,3,2);flamme(b,V(1.25,K+1.0,-.55),.55,3,3)
    return b,((0,5.0,14.5),(0,2.35,0),1.0),[(1.2,3.4,6.2,1.35,5.),(-6,9.5,-5.5,3.6,12.),(-5,8,11,.62,14.)],nacht
def hoehe(b,x,z):
    S=np.array(b.z[:8],float);S=S[S[:,10]==1];G=huellen(S);y=6.
    for _ in range(90):
        d=feld(S,G,x,y,z)[0];y-=d*.8
        if d<.003:break
    return y
def rand():
    b=Bau();B,H=1.05,1.6
    for q in(-1,1):
        b.neu();b.ka((q*(B-.012),0,0),(.012,H,.03),GOLD,.006);b.neu();b.ka((q*(B-.155),0,0),(.01,H-.15,.03),GOLD,.006);b.neu();b.ka((q*(B-.083),0,-.05),(.07,H,.02),TUCH2)
        b.neu();b.ka((0,q*(H-.012),0),(B,.012,.03),GOLD,.006);b.neu();b.ka((0,q*(H-.155),0),(B-.15,.01,.03),GOLD,.006);b.neu();b.ka((0,q*(H-.083),-.05),(B,.07,.02),TUCH2)
    r=np.random.default_rng(3)
    def ranke(a,e,n):
        d=(e-a)/n;L=np.linalg.norm(d);u=d/L;w=V(-u[1],u[0],0)
        for i in range(n):
            s=(-1)**i;p=a+d*i;pts=[p+d*t+w*.034*s*np.sin(t*np.pi)+V(0,0,.01*np.cos(t*6)) for t in np.linspace(0,1,6)]
            b.neu()
            for x,y in zip(pts,pts[1:]):b.rk(x,y,.0125,.0125,HOLZ,.004)
            c=p+d*.5-w*.022*s   # Spirale
            sp=[c+(.028*(1-t*.8))*(np.cos(t*8)*w*s+np.sin(t*8)*u) for t in np.linspace(0,1,9)]
            for x,y in zip(sp,sp[1:]):b.rk(x,y,.0065,.005,HOLZ,.003)
            b.rk(pts[2],pts[2]+w*s*.026+u*.012,.007,.001,HOLZ,.004)
            for k,(o,g) in enumerate(((.12,-1),(.88,1))):
                q=p+d*o-w*s*.03*g*(1 if k else -1)*-1;an=np.degrees(np.arctan2(u[1],u[0]))+(50 if k else 130)*s;b.neu();b.el(q+V(0,0,.012),(.03,.014,.009),GOLD if (i+k)%3 else TUCH,0,dreh=(0,0,an));b.el(q+V(0,0,.012),(.016,.022,.008),GOLD if (i+k)%3 else TUCH,.008,dreh=(0,0,an))
    for q in(-1,1):ranke(V(q*(B-.083),-H+.17,0),V(q*(B-.083),H-.17,0),17);ranke(V(-B+.17,q*(H-.083),0),V(B-.17,q*(H-.083),0),11)
    for x in(-1,1):
        for y in(-1,1):
            c=V(x*(B-.083),y*(H-.083),0);b.neu();b.ka(c-V(0,0,.02),(.08,.08,.03),TUCH,.004);b.neu();b.el(c+V(0,0,.02),(.022,.022,.02),GOLD,0)
            for k in range(8):a=k*np.pi/4;b.neu();b.el(c+V(np.cos(a),np.sin(a),0)*.046+V(0,0,.012),(.024,.011,.012),GOLD if k%2 else LEINEN,0,dreh=(0,0,np.degrees(a)))
    return b,((0,0,20),(0,0,0),.16),[(-2.5,3.5,3.2,2.6,4.),(3,-3,3,.5,4.),(0,0,8,.2,9.)],None
SZ={'rand':rand,'schmied':schmied,'wacht':wacht,'burg':burg}
GR={'burg':(420,911),'rand':(420,640)}
if __name__=='__main__':
    for n in sys.argv[2:]:
        t=time.time();b,(c,z,f),l,hi=SZ[n]();W,H=GR.get(n,(420,640));ss=int(sys.argv[1]);import os;p=n+'.npy';o=np.load(p) if os.path.exists(p) and os.environ.get('ALT') else bild(b,W*2,H*2,c,z,f,l,ss);np.save(p,o);schneiden(o,W*2,H*2,ss,himmel=hi,**(dict(dichte=.27,wand=1.1,weg=1) if n=='burg' else dict(dichte=1.1) if n=='rand' else {})).save(n+'.png');
        if n=='rand':
            im=Image.open('rand.png').convert('RGBA');a=np.array(im);a[...,3]=np.asarray(Image.fromarray(((o[...,0]<90)*255).astype(np.uint8)).resize(im.size,Image.LANCZOS));Image.fromarray(a).save('rand.png')
        print(n,len(b.z),round(time.time()-t,1))
