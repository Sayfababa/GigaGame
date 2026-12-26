import re
exec(open('neu_seite.py').read())
s=open('neu.html').read()
s=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Rüstkammer für mittelalterliche Spielfiguren in sauberem Vektorstil. Fußvolk mit Schwert, Speer, Hellebarde, Bogen und Armbrust, dazu Reiter, Ritter und Herrscher zu Pferd. Helm, Rüstung, Schild, Pferdepanzer und Fell lassen sich einzeln wechseln. Die Krieger stehen, gehen, galoppieren, greifen an, stürzen, duellieren sich oder treten zur Heerschau an.">',s)
r("#k button:last-child{grid-column:1/-1}","")
r("#m{grid-template-columns:repeat(3,1fr)}#w{grid-template-columns:repeat(6,1fr)}#w button{grid-column:span 2}#w button:nth-child(n+4){grid-column:span 3}","#m{grid-template-columns:repeat(12,1fr)}#m button{grid-column:span 4}#m button:nth-child(-n+4){grid-column:span 3;font-size:16px}#w{grid-template-columns:repeat(3,1fr)}")
r("button:disabled{opacity:.6;cursor:default}","button:disabled,#m button:disabled{opacity:.6;cursor:default}")
# Bewegungen des Reiters
r("/* Bewegung ohne Angriff","""WA.push({n:'Lanze',dauer:2.1,treff:.95,ab:150,ruhe:{ax:130,ay:148,wa:-68},tot:{wa:-92},takt:kt({ax:130,ay:148,wa:-68},[[0,{}],[.5,{ax:134,ay:133,wa:-6,ko:8,k:-3,d:-6}],[.8,{ax:130,ay:133,wa:-3,ko:10,k:-5,d:-8}],[.95,{ax:152,ay:130,wa:-2,ko:16,k:-7,d:-12},hart],[1.25,{ax:150,ay:130,wa:-1,ko:15,k:-7,d:-12},lin],[2.1,{}]])});
/* Schwerthieb vom Pferd: aufrecht getragen, nach vorn unten geschlagen */
const RS={o:-6,u:-74,s:-112},RHIEB=[[0,p(RS),soft],[.34,p({ko:-6,k:4,o:-160,u:-180,s:-182,d:8}),soft],[.46,p({ko:-9,k:5,o:-176,u:-200,s:-206,d:10}),lin],[.56,p({ko:12,k:-4,o:-96,u:-84,s:-36,d:-8}),hart],[.63,p({ko:18,k:-7,o:-46,u:-50,s:20,d:-12}),aus],[.85,p({ko:17,k:-6,o:-42,u:-46,s:26,d:-11}),lin],[1.35,p(RS),soft]];
const SITZ={a1:-68,a2:2,b1:-68,b2:2,x:0,hy:0,rock:0};
/* Oberkörper sitzt auf dem Pferd: ph = Haltung des Pferdes */
const reit=(h,ph)=>{const o={...h,...SITZ,ko:h.ko*.75+(ph.lehn||0),rock:-.1-(ph.wind||0)*.5,ritt:ph};delete o.gang;return o};
const rruhe=(h,w)=>w?halt(h,w):{...h,o:RS.o+h.o,u:RS.u+h.u,s:RS.s+h.s*.6};
const rtakt=w=>w?WA[w].takt:RHIEB;
/* Pferd: Hufe stehen fest am Boden, die Beine folgen */
const PF={steh:{},schritt:{takt:1.3,S:21,st:.62,hub:9,ph:[.25,.75,0,.5]},galopp:{takt:.56,S:44,st:.3,hub:27,ph:[.52,.40,.1,0]}},PZ=.92;
for(const k in PF){const g=PF[k];g.tempo=g.S?2*g.S/(g.st*g.takt)*PZ:0}
function huf(f,g){f=(f%1+1)%1;if(f<g.st){const v=f/g.st;return{x:g.S*(1-2*v),hoch:0,w:0,roll:zw(.75,1,v)}}
 const v=(f-g.st)/(1-g.st);return{x:-g.S+2*g.S*(v*.3+soft(v)*.7),hoch:M.sin(M.PI*v**.85)*g.hub,w:zw(0,.25,v)*(1-zw(.55,.95,v))*(g.hub>20?70:48)+(1-zw(0,.3,v))*24,roll:0}}
function pferdHaltung(art,t){const g=PF[art],W2=2*M.PI;
 if(art=='steh')return{dy:0,neig:0,hals:M.sin(t*.8)*2,kopf:M.sin(t*.8+1)*3,schweif:M.sin(t*1.7)*7+M.sin(t*.6)*4,wind:0,lehn:0,F:[0,0,0,0].map(()=>({x:0,hoch:0,w:0,roll:0}))};
 const f=t/g.takt,F=g.ph.map(q=>huf(f+q,g));
 if(art=='schritt')return{dy:1.4+M.cos(f*2*W2)*1.3,neig:M.sin(f*2*W2)*.7,hals:3+M.sin(f*2*W2+.6)*3,kopf:-M.sin(f*2*W2)*2,schweif:M.sin(f*W2)*7+4,wind:.03+M.sin(f*2*W2)*.03,lehn:0,F};
 return{dy:5+M.sin(f*W2+.6)*6,neig:M.sin(f*W2-.6)*4.5,hals:15-M.sin(f*W2-.9)*7,kopf:-9+M.sin(f*W2-1.2)*4,schweif:48+M.sin(f*W2)*9,wind:.3+M.sin(f*W2)*.08,lehn:9+M.sin(f*W2)*2.5,F}}
/* Bewegung ohne Angriff""")
r("function skelett(h,w=0){const J={},g=h.gang;\n if(g)","function skelett(h,w=0){const J={},g=h.gang;\n if(h.ritt){const H=J.hA=[HU.A[0]+6,HU.A[1]-2],K=J.kA=plus(H,dreh(V1,[0,0],h.a1+14));J.fA=plus(K,dreh(V2,[0,0],h.a2+9));J.wA=[h.a1+14,h.a2+9,-6]}\n else if(g)")
r("if(w==1)J.waffe=H;","if(w==1||w==5)J.waffe=H;")
r("if(w==1){mal('speer',J.waffe,h.wa);vorn()}","if(w==1||w==5){mal(w==1?'speer':'lanze',J.waffe,h.wa);vorn()}")
# Zeichnen
r("c.save();c.translate(ox,oy);c.scale(sp*z,z);\n const L=","c.save();c.translate(ox,oy);c.scale(sp*z,z);\n const PH=h.ritt;let RV=[0,0];if(PH){const a=PH.neig*rad;RV=[-6,-59+PH.dy*PZ-2*M.sin(a)]}\n const L=")
r("c.beginPath();c.ellipse(h.x-L*112,-5+L*3,46+L*66,9+L*3,0,0,7);c.fill();\n c.translate(-163,-250);","c.beginPath();if(PH)c.ellipse(-4,-5,98,11,0,0,7);else c.ellipse(h.x-L*112,-5+L*3+(h.luft||0),46+L*66,9+L*3,0,0,7);c.fill();\n c.translate(-163+RV[0],-250+RV[1]);")
r("const a=folge(Q.takt,v0+i/40*(e-v0)),k=","const a0=folge(PH?rtakt(w):Q.takt,v0+i/40*(e-v0)),a=PH?reit(a0,PH):a0,k=")
r("e=RAND?n+'_rand':P.f?n+'_'+f:n,","e=RAND?n+'_rand':P.f?n+'_'+f:P.c?n+'_'+FELL[K.fell||0]:n,")
r("if(k){const g=148-160+P.p[1],","if(k){const g=o.g??148-160+P.p[1],")
r(" const alles=()=>{"," const alles=()=>{if(PH)pferd(PH,K,mal,c,RV,J,Q,PH);")
r("for(const n of['B','A']){const e=","for(const n of PH?['A']:['B','A']){const e=")
r("let RAND=0,farbe=","""/* Pferd zeichnen: ferne Beine, Schweif, Leib, nahe Beine, Hals, Kopf, Panzer, Sattel */
function pferd(P,K,mal,c,RV){const L0=[0,-115],um=q=>{const v=dreh(q,L0,P.neig);return[v[0]+L0[0],v[1]+L0[1]+P.dy]},wind=P.wind||0;c.save();c.translate(163-RV[0],250-RV[1]);c.scale(PZ,PZ);
 const bein=(i,vorn,fern)=>{const q=P.F[i],a=vorn?44:36,b=vorn?36:42,o={fern};let S=um(vorn?[44+(fern?7:0),-93]:[-55+(fern?7:0),-106]);const n=fern?-4:0,w=q.w+q.roll*22;
  let T=[(vorn?46:-58)+(fern?7:0)+q.x-q.roll*3,-14+n-q.hoch-q.roll*3],v=vek(S,T),l=lang(v);const m=M.min(l,a+b-.3);S=plus(S,[v[0]*(1-m/l),v[1]*(1-m/l)]);v=[v[0]/l*m,v[1]/l*m];
  const z=(a*a+m*m-b*b)/(2*m),k=M.sqrt(M.max(0,a*a-z*z))*(vorn?1:-1),e=[v[0]/m,v[1]/m],G2=[S[0]+e[0]*z+e[1]*k,S[1]+e[1]*z-e[0]*k],F=plus(S,v),t=vorn?'pf_v':'pf_h';
  mal('pf_huf',F,w,0,o);mal(t+'u',G2,ri(vek(G2,F))-90,0,o);mal(t+'o',S,ri(vek(S,G2))-90,0,o)};
 bein(3,0,1);bein(1,1,1);mal('pf_schweif',um([-80,-136]),P.schweif+P.neig);
 const wh=P.hals+P.neig,H=um([48,-122]),kopf=plus(H,dreh([44,-74],[0,0],wh)),wk=wh+P.kopf-P.hals*.45;
 mal('pf_hals',H,wh);mal('pf_leib',um(L0),P.neig);bein(2,0,0);bein(0,1,0);
 if(K.pferd>1)mal(K.pferd==2?'pf_hkette':'pf_hdecke',H,wh);
 mal('pf_kopf',kopf,wk);if(K.pferd>1)mal('pf_stirn',kopf,wk);mal('pf_zaum',kopf,wk);
 if(K.pferd>1)mal(K.pferd==2?'pf_kette':'pf_decke',um(L0),P.neig,-wind*(K.pferd==3?1:.6),{g:4});
 mal(K.pferd==1?'pf_sattel':'pf_sitz',um(L0),P.neig);
 if(!RAND){const m=plus(kopf,dreh([26,36],[0,0],wk)),e=um([22,-150]);for(const[f,b]of[['#2a1b12',3.4],['#6f492c',1.9]]){c.strokeStyle=f;c.lineWidth=b;c.lineCap='round';c.beginPath();c.moveTo(...m);c.quadraticCurveTo((m[0]+e[0])/2-4,(m[1]+e[1])/2+13,...e);c.stroke()}}
 c.restore()}
let RAND=0,farbe=""")
# Auswahl
r("schaerpe:['Schärpe',['Ohne','Umgelegt']]};","schaerpe:['Schärpe',['Ohne','Umgelegt']],\n waffe:['Waffe',WA.map(w=>w.n)],pferd:['Pferd',['Ohne','Sattel','Kettenpanzer','Volle Decke']],fell:['Fell',['Brauner','Rappe','Schimmel','Fuchs']]};\nconst FELL=['braun','rappe','schimmel','fuchs'],WZU=[0,5,3,4];/* Waffen, die zu Pferd gehen */")
r("schaerpe,waffe)=>({n,kopf,rumpf,arm,bein,schild,ruecken,schaerpe,waffe});","schaerpe,waffe,pferd=0,fell=0)=>({n,kopf,rumpf,arm,bein,schild,ruecken,schaerpe,waffe,pferd,fell});")
r("tr('Pavesenträger',10,9,4,4,4,2,0,4)]];","tr('Pavesenträger',10,9,4,4,4,2,0,4)],\n[tr('Reiter',3,3,2,1,0,0,0,0,1,0),tr('Panzerreiter',8,6,4,4,3,0,0,5,2,1),tr('Ritter zu Pferd',9,10,5,5,3,1,0,5,3,2)]];")
r("tr('Herrscher',11,12,6,6,3,1,0,0)];","tr('Herrscher',11,12,6,6,3,1,0,0),tr('Reitender Schütze',6,1,1,1,4,0,0,3,1,3),tr('Herrscher zu Pferd',11,12,6,6,3,1,0,0,3,1)];")
r("for(const k of TK)o[k]=M.random()*WAHL[k][1].length|0;return o}","for(const k of TK)o[k]=M.random()*WAHL[k][1].length|0;o.waffe=kleid.waffe;o.pferd=kleid.pferd?1+M.random()*3|0:0;return o}")
r("let klasse=0,kleid={...TRUPPE[0][2]},feind={...TRUPPE[0][1]};","let klasse=5,kleid={...TRUPPE[5][2]},feind={...TRUPPE[5][1]};")
r("$('w').innerHTML=WA.map((v,i)=>`<button data-w=\"${i}\">${v.n}</button>`)","$('w').innerHTML=[...WA.slice(0,5).map(v=>v.n),'Zu Pferd'].map((v,i)=>`<button data-w=\"${i}\">${v}</button>`)")
r("feind={...F,waffe:kleid.waffe};if(modus=='heer'||w!=kleid.waffe)","feind={...F,waffe:kleid.waffe,pferd:kleid.pferd?F.pferd||1:0};if(modus=='galopp'&&!kleid.pferd)modus='gehen';if(modus=='heer'||w!=kleid.waffe)")
r("if(modus=='stehen'||modus=='gehen'||modus=='heer')modus='hieb',t0=T;","if(modus=='stehen'||modus=='gehen'||modus=='heer'||modus=='galopp')modus=i==5?'galopp':'hieb',t0=T;")
r("nimm(SONDER[i],SONDER[(+i+1)%4])","nimm(SONDER[i],SONDER[(+i+1)%6])")
r("nimm({...zufall(),waffe:kleid.waffe},zufall())","nimm(zufall(),zufall())")
r("kleid[k]=(kleid[k]+1)%WAHL[k][1].length;if(modus=='heer')setz('stehen');","""const alt=kleid.waffe;if(k=='waffe'){const L=kleid.pferd?WZU:[0,1,2,3,4];kleid.waffe=L[(L.indexOf(kleid.waffe)+1)%L.length]}else kleid[k]=(kleid[k]+1)%WAHL[k][1].length;
 if(k=='pferd'){if(kleid.pferd&&(alt==1||alt==2))kleid.waffe=5;if(!kleid.pferd&&alt==5)kleid.waffe=1;feind.pferd=kleid.pferd?feind.pferd||1:0}feind.waffe=kleid.waffe;if(alt!=kleid.waffe||k=='pferd')setz(modus=='galopp'&&!kleid.pferd?'gehen':modus);if(modus=='heer')setz('stehen');""")
r("function malK(){klasse=kleid.waffe;","function malK(){klasse=kleid.pferd?5:kleid.waffe;")
r("gl=t=>t.waffe==kleid.waffe&&TK.every(k=>t[k]==kleid[k]||k=='schild'&&WA[kleid.waffe].beide)","gl=t=>TK.every(k=>t[k]==kleid[k]||k=='schild'&&WA[kleid.waffe].beide||k=='fell'&&!kleid.pferd)")
r("zu=k=='schild'&&!!WA[kleid.waffe].beide;b.disabled=zu;b.lastChild.textContent=zu?'Beide Hände belegt':","zu=k=='schild'&&!!WA[kleid.waffe].beide||k=='fell'&&!kleid.pferd;b.disabled=zu;b.lastChild.textContent=zu?k=='fell'?'Ohne Pferd':'Beide Hände belegt':")
r("b.setAttribute('aria-pressed',b.dataset.m==modus));document.querySelectorAll('[data-f]')","{b.disabled=b.dataset.m=='galopp'&&!kleid.pferd;b.setAttribute('aria-pressed',b.dataset.m==modus)});document.querySelectorAll('[data-f]')")
r("gehen:'Gehen',hieb","gehen:'Gehen',galopp:'Galopp',hieb")
r("else setz('heer')","else setz('heer')",0)
r("setz('heer');requestAnimationFrame","setz(ruhig?'stehen':'galopp');requestAnimationFrame")
r("/^(schenkel|schaft|fuss|ober|unter)/","/^(schenkel|schaft|fuss|ober|unter|pf_[vh][ou]|pf_huf)/")
# Heerschau: Fußvolk oder Reiter
r("function heerschau(){const n=ALLE.length,","""function heerschau(){if(kleid.pferd){const RT=RITT,sp=W>700?5:2,ze=M.ceil(RT.length/sp),z=M.min(W/(sp*235+20),(H-16)/(ze*300+20));
  RT.forEach((a,i)=>{const y=i/sp|0,x=i%sp,an=M.min(sp,RT.length-y*sp);figur(reit(rruhe(stehen(T+i*1.7),a.waffe),pferdHaltung('steh',T+i*2.3)),farbe,1,W/2+(x-(an-1)/2)*235*z,H-12-(ze-1-y)*300*z,z,{u:9,flug:0},a)});return}
 const ALLE=FUSS,n=ALLE.length,""")
r("const ALLE=[...TRUPPE.flat(),...SONDER];","const ALLE=[...TRUPPE.flat(),...SONDER],FUSS=ALLE.filter(a=>!a.pferd),RITT=ALLE.filter(a=>a.pferd);")
r("if(modus=='heer'){heerschau();return}","if(modus=='heer'){heerschau();return}\n if(kleid.pferd){zuPferd(t,dt);return}")
r("/* Alle Krieger zusammen","""/* Alles zu Pferd. Beim Treffer bleibt der Reiter zurück und das Pferd läuft allein weiter */
const LEER={ohne:1};let halt2=0;
function abwurf(f,w){/* f = Sekunden seit dem Treffer */const h=halt(folge(FALL,M.min(2.6,f+.06)),w,M.min(2.6,f+.06)),v=M.min(1,f/.8);h.luft=62*(1-v*v);return h}
function zuPferd(t,dt){const w=kleid.waffe,Q=WA[w],D=rtakt(w),dauer=D[D.length-1][0],steht=modus=='stehen',duell=modus=='duell',hoch=w==5?345:w==0&&modus!='stehen'&&modus!='gehen'?335:290;
 const zeig=(h,K,f,sp,x,y,z,wer=LOS)=>figur(h,f,sp,W/2+x*z,y,z,wer,K);
 const allein=(P,K,f,sp,x,y,z)=>figur(reit(p({}),P),f,sp,W/2+x*z,y,z,LOS,{...K,leer:1});
 if(!duell){const z=M.min((H-26)/hoch,W/(modus=='hieb'&&w==5?345:270)),y=H-34*z,vx=modus=='hieb'&&w==5?-34:-12;
  if(modus=='fallen'){const u=t%3.8,ab=.45,f=u-ab;let P=pferdHaltung('galopp',t);if(f<0){weg+=dt*PF.galopp.tempo/1;boden(y,z);zeig(reit(rruhe(stehen(T),w),P),kleid,farbe,1,vx,y,z);ev=0}
   else{const rest=M.max(0,.5-f);weg+=dt*PF.galopp.tempo*rest*1.2;boden(y,z);allein(P,kleid,farbe,1,vx+PF.galopp.tempo*M.max(0,f-.12)*M.min(1,f*2),y,z);const h=abwurf(f,w);zeig(h,{...kleid,pferd:0},farbe,1,vx+20*zw(0,.9,f)+40,y-h.luft*z,z);if(f>.82&&!ev){ev=1;wolke(-60,0,18)}}
  }else{const art=steht?'steh':modus=='gehen'?'schritt':modus=='hieb'&&Q.fern?'steh':'galopp',P=pferdHaltung(art,t);weg+=dt*PF[art].tempo||0;boden(y,z);let h=rruhe(stehen(T),w);A.u=9;A.flug=1;
   if(modus=='hieb'){const u=t%(dauer+.5);if(u<dauer){h=folge(D,u);A.u=u}}zeig(reit(h,P),kleid,farbe,1,vx,y,z,A)}
  staubBild(dt,W/2,y,z,1);return}
 /* Anritt: beide reiten aufeinander zu, der Gegner wird aus dem Sattel geworfen */
 const g2=farbe=='blau'?'rot':'blau',z=M.min((H-26)/(hoch+20),W/(Q.fern?600:470)),y=H-34*z;
 if(Q.fern){const an=1.2,V=PF.schritt.tempo,st=an+.2,fl=.42,tr=st+Q.treff+fl,ZZ=tr+3.4,u=t%ZZ,xx=175+V*M.max(0,an-u),P=pferdHaltung(u<an?'schritt':'steh',u<an?u-an:T);boden(y,z);let h=rruhe(stehen(T),w);A.u=9;A.flug=fl;
  if(u>st&&u<st+dauer){A.u=u-st;h=folge(D,A.u)}
  if(u<tr)zeig(reit(rruhe(stehen(T+1),w),pferdHaltung(u<an?'schritt':'steh',u<an?u-an+.4:T+2)),feind,g2,-1,xx,y,z);
  else{const f=u-tr,a=abwurf(f,w);allein(pferdHaltung('steh',T+2),feind,g2,-1,xx,y,z);zeig(a,{...feind,pferd:0},g2,-1,xx-125*zw(0,.85,f),y-a.luft*z,z);if(f>.82&&!ev){ev=1;wolke(xx-10,0,14)}if(f<.5)ev=0}
  zeig(reit(h,P),kleid,farbe,1,-xx,y,z,A);
 }else{const V=PF.galopp.tempo*.8,nah=w==5?122:88,tr=1.1,ZZ=tr+3.6,u=t%ZZ,x=nah+V*(tr-u),t1=tr-(w?Q.treff:.6);boden(y,z);let h=rruhe(stehen(T),w),e=rruhe(stehen(T+1),w);A.u=9;
  if(u>t1&&u<t1+dauer){A.u=u-t1;h=folge(D,A.u);if(w==5){e=folge(D,M.min(.8,A.u))}}
  const PA=pferdHaltung('galopp',u*.8),PE=pferdHaltung('galopp',u*.8+.2);
  if(u<tr)zeig(reit(e,PE),feind,g2,-1,x,y,z);
  else{const f=u-tr,a=abwurf(f,w);allein(PE,feind,g2,-1,x,y,z);zeig(a,{...feind,pferd:0},g2,-1,nah-(w==5?235:180)*(1-(1-M.min(1,f/1))**2),y-a.luft*z,z);if(f>.82&&!ev){ev=1;wolke(nah-110,0,16)}if(f<.5)ev=0}
  zeig(reit(h,PA),kleid,farbe,1,-x,y,z,A)}
 staubBild(dt,W/2,y,z,1)}
const LOS={u:9,flug:0};
function staubBild(dt,m,y,z,q0){for(const q of staub){q.l-=dt*1.3;q.x+=q.vx*dt;q.y+=q.vy*dt;c.globalAlpha=M.max(0,q.l)*.5;c.fillStyle='#a58a5a';c.beginPath();c.arc(m+q.x*z*q0,y+q.y*z,q.r*(1.6-q.l*.6)*z,0,7);c.fill()}c.globalAlpha=1;staub=staub.filter(q=>q.l>0)}
/* Alle Krieger zusammen""")
r("const LEER={ohne:1};let halt2=0;\n","")
r("if(PH)pferd(PH,K,mal,c,RV,J,Q,PH);","if(PH)pferd(PH,K,mal,c,RV);if(K.leer)return;")
r("window.__alle=ALLE;window.__k=(k,g)=>{kleid={...kleid,...k};feind.waffe=kleid.waffe;","window.__alle=ALLE;window.__huf=art=>{const g=PF[art];let r=0;for(let f=0;f<g.st*.74;f+=.01){const a=huf(f,g),b=huf(f+.001,g);r=M.max(r,M.abs((b.x-a.x)*PZ/(.001*g.takt)+g.tempo))}return r.toFixed(3)};window.__k=(k,g)=>{kleid={...kleid,...k};feind.waffe=kleid.waffe;feind.pferd=kleid.pferd?feind.pferd||1:0;")
# Stangenwaffen aufrecht neben dem Körper
r("SP={ax:126,ay:162,wa:-83},HE={ax:134,ay:158,wa:-58,bs:42}","SP={ax:93,ay:130,wa:-90,el:1,ex:115,ey:127},HE={ax:93,ay:130,wa:-90,bs:44,fr:1,el:1,ex:115,ey:127}") if "HE={ax:134" in s else r("SP={ax:126,ay:162,wa:-83},HE={ax:126,ay:163,wa:-43,bs:46}","SP={ax:93,ay:130,wa:-90,el:1,ex:115,ey:127},HE={ax:93,ay:130,wa:-90,bs:44,fr:1,el:1,ex:115,ey:127}")
r("pf:0,sn:0};","pf:0,sn:0,fr:0};")
r("treff:.62,ab:104,ruhe:SP,tot:{wa:-92}","treff:.62,ab:117,ruhe:SP,tot:{wa:-92,ax:124,ay:150,el:0}")
r("treff:.72,ab:90,ruhe:HE,tot:{wa:-92},klinge:[[72,0],[104,14]]","treff:.72,ab:106,ruhe:HE,tot:{wa:-92,ax:124,ay:150,el:0},klinge:[[72,0],[114,18]]")
a=s.index("{n:'Speer'");b=s.index("{n:'Bogen'",a);q=s[a:b]
import re as _r
q=_r.sub(r"\{(ax:\d+,ay:\d+,wa:-?\d+)",lambda m:"{"+m.group(1)+",el:0,fr:0",q)
s=s[:a]+q+s[b:]
r("F=plus(H,dreh([h.bs,0],[0,0],h.wa))","F=plus(H,dreh([h.bs,0],[0,0],h.wa));const q=an(203,157);F=[F[0]+(q[0]-F[0])*h.fr,F[1]+(q[1]-F[1])*h.fr]")
r("if(w==1||w==3){o.ax-=S*17;o.ay-=M.abs(S)*2}if(w==1)o.wa+=S*3;","if(w==3){o.ax-=S*17;o.ay-=M.abs(S)*2}if(w==1||w==2){o.ax-=S*3;o.ay-=7;o.ey-=5;o.wa+=6+S*2.5-h.ko*.4}")
r("if(w==2)o.wa+=S*2.5;","")
r("o.wa+=b*.7}","if(w!=1&&w!=2)o.wa+=b*.7;else o.ay-=b*.6}")
r("w==1?234:222)","w==1||w==2?modus=='fallen'?240:276:222)")
r("(duell?292:modus=='hieb'?w==3||w==4?240:278","(duell?w==1||w==2?320:292:modus=='hieb'?w==3||w==4?240:w==2?330:w==1?285:278")
r("[255,335,320,290,290][w]","[255,405,345,290,290][w]");r("[0,34,28,22,22][w]","[0,12,14,22,22][w]")
s=s.replace("(ze*215+30)","(ze*250+16)").replace("(ze-1-y)*215*z","(ze-1-y)*250*z")
# Schwert zu Pferd leicht nach vorn, damit das Gesicht frei bleibt
r("const RS={o:-6,u:-74,s:-112}","const RS={o:-4,u:-70,s:-88}")
r("kf*(duell?145:55))","kf*(duell?145:w==1||w==2?135:55))");r("(duell?-104:128)*kf*z-","(duell?-104:w==1||w==2?172:128)*kf*z-")
open('pferd.html','w').write(s)
