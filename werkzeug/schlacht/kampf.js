/* Kampfrechnung ohne Bild. Seite 1 = du (links), Seite -1 = Feind (rechts). Alle Zahlen sind Startwerte. */
const BW=2200,BH=1900,SPUR=l=>230+380*l,SPALTE=[170,340,510,680];
const ART={speer:{hp:100,dmg:23,sep:205,v:88,w:1,dauer:1.45,treff:.62,schild:1},schwert:{hp:125,dmg:27,sep:145,v:92,w:0,dauer:1.25,treff:.57,schild:1},helle:{hp:110,dmg:37,sep:190,v:86,w:2,dauer:1.7,treff:.72},
 bogen:{hp:70,dmg:14,sep:150,v:92,w:3,dauer:2.7,treff:1.62,weit:1050},armbrust:{hp:75,dmg:23,sep:150,v:88,w:4,dauer:3.5,treff:1,weit:950},reiter:{hp:165,dmg:31,sep:215,v:310,w:5,dauer:2.1,treff:.95,schild:1,pferd:1}};
/* Wer ist gegen wen stark */
const KONTER={speer:{reiter:2.1,schwert:.85},schwert:{speer:1.3,helle:1.15,bogen:1.3,armbrust:1.3},helle:{reiter:1.5,schwert:1.1},bogen:{helle:1.2,reiter:.9},armbrust:{reiter:1.25,schwert:1.1},reiter:{bogen:1.8,armbrust:1.8,schwert:1.15,speer:.6,helle:.85}};
const TRUPPS=[['Speere','speer',4],['Schwerter','schwert',4],['Hellebarden','helle',3],['Schützen','bogen',4],['Reiter 1','reiter',3],['Reiter 2','reiter',3]];
const FORM={linie:'Linie',wall:'Schildwall',keil:'Keil',kreis:'Kreis'},BEFEHL={halten:'Halten',vor:'Angreifen',oben:'Oben herum',unten:'Unten herum',flucht:'Scheinflucht'},WANN={sofort:'Sofort',spaet:'Nach 8 Sekunden',nah:'Wenn der Feind nah ist',zeichen:'Auf mein Zeichen'};
const WALD=(l,s)=>(l==0||l==4)&&s<2;
/* Plan je Trupp: [Reihe 0-4 von oben, Tiefe 0-3 nach vorn, Aufstellung, Befehl, Wann] */
const TAKTIK=[
{id:'wall',n:'Schildwall',wo:'Hastings, 1066',txt:'Fußvolk steht Schild an Schild und hält. In Hastings hielt der englische Wall den normannischen Reitern stundenlang stand.',tipp:'Lass den Feind anrennen. Gib das Zeichen für deine Reiter, wenn er müde ist.',plan:[[1,3,'wall','halten','sofort'],[2,3,'wall','halten','sofort'],[3,3,'wall','halten','sofort'],[2,1,'linie','halten','sofort'],[1,0,'linie','oben','zeichen'],[3,0,'linie','unten','zeichen']]},
{id:'flucht',n:'Scheinflucht',wo:'Hastings, 1066',txt:'Die Reiter greifen an und tun dann so, als ob sie fliehen. Wer ihnen nachläuft, reißt seine eigene Reihe auf. Ob es in Hastings geplant war, ist unter Historikern umstritten.',tipp:'Gib das Zeichen, sobald der Feind deinen Reitern nachläuft.',plan:[[1,2,'linie','vor','zeichen'],[2,2,'linie','vor','zeichen'],[3,2,'linie','vor','zeichen'],[2,1,'linie','halten','sofort'],[1,3,'linie','flucht','sofort'],[3,3,'linie','flucht','sofort']]},
{id:'ring',n:'Speerring',wo:'Falkirk, 1298, und Bannockburn, 1314',txt:'Die Schotten stellten Speerträger in dichten Ringen auf. Reiter kamen nicht hinein. In Falkirk brachen Bogenschützen die Ringe, denn sie standen still und ungeschützt.',tipp:'Stark gegen Reiter, schwach gegen Schützen. Jag die Schützen auf dein Zeichen mit Reitern.',plan:[[1,3,'kreis','halten','sofort'],[2,2,'kreis','halten','sofort'],[3,3,'kreis','halten','sofort'],[2,1,'linie','halten','sofort'],[0,2,'linie','oben','zeichen'],[4,2,'linie','unten','zeichen']]},
{id:'reserve',n:'Verborgene Reserve',wo:'Tagliacozzo, 1268',txt:'Karl von Anjou versteckte seine besten Ritter hinter einem Hügel. Als der Feind schon plünderte, griffen sie an und drehten die Schlacht.',tipp:'Die Reiter lauern im Wald. Gib das Zeichen erst, wenn der Feind gebunden ist.',plan:[[1,2,'linie','vor','nah'],[2,3,'linie','vor','nah'],[3,2,'linie','vor','nah'],[2,1,'linie','halten','sofort'],[0,1,'keil','vor','zeichen'],[4,1,'keil','vor','zeichen']]},
{id:'zange',n:'Zange',wo:'Cannae, 216 v. Chr.',txt:'Hannibal umfasste die Römer von beiden Seiten zugleich. Das ist Antike, kein Mittelalter, wurde aber zum Vorbild für viele Feldherren.',tipp:'Die Mitte muss halten, bis die Reiter im Rücken des Feindes sind.',plan:[[1,2,'linie','vor','spaet'],[2,2,'wall','halten','sofort'],[3,2,'linie','vor','spaet'],[2,1,'linie','halten','sofort'],[0,2,'linie','oben','sofort'],[4,2,'linie','unten','sofort']]},
{id:'keil',n:'Reiterkeil',wo:'Hiltersried, 1433',txt:'Nach dem Beschuss mit Armbrüsten ritten die Ritter im Keil gegen das Lager der Hussiten und brachen hinein.',tipp:'Erst schießen, dann mit aller Wucht durch die Mitte. Hüte dich vor Speeren.',plan:[[1,1,'linie','vor','spaet'],[2,1,'linie','vor','spaet'],[3,1,'linie','vor','spaet'],[2,2,'linie','halten','sofort'],[1,3,'keil','vor','spaet'],[3,3,'keil','vor','spaet']]},
{id:'pfeil',n:'Pfeilhagel',wo:'Crécy, 1346',txt:'Das englische Heer stand am Hang und wartete. Die Langbogenschützen schlugen einen französischen Angriff nach dem anderen zurück.',tipp:'Halte die Reihe geschlossen, die Schützen machen die Arbeit.',plan:[[1,3,'linie','halten','sofort'],[2,2,'linie','halten','sofort'],[3,3,'linie','halten','sofort'],[2,3,'linie','halten','sofort'],[1,1,'linie','vor','nah'],[3,1,'linie','vor','nah']]}];
/* Plätze in der Aufstellung, dir = Blickrichtung */
function platz(form,i,n,pf,dir){const dy=pf?120:form=='wall'?54:82,dx=pf?235:115;
 if(form=='keil'){let k=0,a=0;while(i>=a+k+1){a+=k+1;k++}const j=i-a;return[-dir*k*dx*.8+dir*60,(j-k/2)*dy*1.25,dir]}
 if(form=='kreis'){const w=i/n*Math.PI*2+.4,r=pf?170:46+n*13;return[Math.cos(w)*r,Math.sin(w)*r*.8,Math.cos(w)>=0?1:-1]}
 const re=n>4?2:1,je=Math.ceil(n/re),r=i/je|0,j=i%je,an=Math.min(je,n-r*je);return[-dir*r*dx,(j-(an-1)/2)*dy+r*18,dir]}
function kampf(planA,planB,gross,zuf=Math.random){
 const S={t:0,leute:[],trupps:[],pfeile:[],pferde:[],melde:[],ende:0,ton:[],zahl:{},kontakt:0,ruhe:0},z=(a=1)=>zuf()*a;
 S.z1={flanke:0,anprall:0,speerstop:0,pfeiltod:0,falle:0,gelockt:0,gebunden:0};S.z2={flanke:0,anprall:0,speerstop:0,pfeiltod:0,falle:0,gelockt:0,gebunden:0};
 const za=s=>s>0?S.z1:S.z2,sag=(x,w=1)=>S.melde.push({x,w,t:S.t});
 for(const[s,P]of[[1,planA],[-1,planB]])P.forEach((q,i)=>{const[n,art,an]=TRUPPS[i],zahl=an*(gross?2:1),T={s,i,n,art,zahl,moral:100,form:q[2],befehl:q[3],wann:q[4],los:0,ax:s>0?SPALTE[q[1]]:BW-SPALTE[q[1]],ay:SPUR(q[0]),versteckt:WALD(q[0],q[1]),phase:'warten',leute:[],weg:0,ph:0,kt:0};
  T.x0=T.ax;S.trupps.push(T);
  for(let j=0;j<zahl;j++){const a=art=='bogen'&&j%2?'armbrust':art,o=platz(T.form,j,zahl,ART[a].pferd,s),m={s,T,j,art:a,A:ART[a],x:T.ax+o[0],y:T.ay+o[1],hp:ART[a].hp,blick:o[2],akt:'steh',u:0,weg:z(300),kalt:z(1.5),anl:0,nr:S.leute.length,wart:z(.4),v:0,saat:z(9)};T.leute.push(m);S.leute.push(m)}});
 const lebt=m=>m.hp>0&&!m.weg_,da=T=>T.leute.filter(lebt);
 const name=T=>(T.s>0?'Deine ':'Feindliche ')+T.n.replace(/ \d/,'');
 S.los=T=>{if(T.los)return;T.los=1;T.phase=T.befehl=='halten'?'halten':T.befehl=='flucht'?'locken':T.befehl;T.ph=0;if(T.versteckt&&T.phase!='halten'){T.versteckt=0;T.ueber=S.t;sag(T.s>0?'Deine Reserve bricht aus dem Wald!':'Hinterhalt! Der Feind bricht aus dem Wald!',3)}};
 S.zeichen=s=>{let n=0;for(const T of S.trupps)if(T.s==s&&!T.los&&T.wann=='zeichen'&&da(T).length){S.los(T);n++}for(const T of S.trupps)if(T.s==s&&T.phase=='zurueck'&&T.befehl=='flucht'){T.phase='vor';n++}if(n)sag(s>0?'Dein Zeichen! Die Truppe rückt vor.':'Der Feind gibt ein Zeichen.',2);return n};
 S.befiehl=(T,b)=>{if(T.phase=='flieht')return;T.los=1;T.ph=0;T.frei=1;T.befehl=b;if(b!='halten'&&T.versteckt){T.versteckt=0;T.ueber=S.t}
  if(b=='halten'){const L=da(T);if(L.length){T.ax=L.reduce((a,m)=>a+m.x,0)/L.length;T.ay=L.reduce((a,m)=>a+m.y,0)/L.length}T.phase='halten'}else if(b=='zurueck'){T.phase='zurueck';T.rz=1}else T.phase=b=='flucht'?'locken':b};
 const stirb=(m,wer,art)=>{m.hp=0;m.akt='fall';m.u=0;m.tot=S.t;const T=m.T;T.moral-=62/T.zahl;for(const Q of S.trupps)if(Q.s==m.s&&Q!=T&&Math.hypot(Q.mx-m.x,Q.my-m.y)<420)Q.moral-=9/T.zahl;if(m.A.pferd){S.pferde.push({x:m.x,y:m.y,s:m.blick,m,weg:m.weg,v:120,ab:S.t});m.vonPferd=1}if(art=='pfeil')za(-m.s).pfeiltod++;S.ton.push('tod')};
 const treffer=(m,z_,d,art)=>{/* m schlägt z_ */if(!lebt(z_))return;const F=z_.T.form,steht=z_.T.phase=='halten'||z_.T.phase=='warten',vorn=Math.sign(m.x-z_.x)==z_.blick||F=='kreis'&&steht;let f=(KONTER[m.art]?.[z_.art]||1)*(.8+zuf()*.4);
  if(art=='pfeil'){if(z_.A.schild&&vorn&&!z_.A.pferd)f*=.65;if(steht&&F=='wall'&&vorn)f*=.35;if(steht&&F=='kreis')f*=1.35}
  else{if(!vorn){f*=1.7;z_.T.moral-=4.2;za(m.s).flanke++;if(za(m.s).flanke==3)sag(m.s>0?'Deine Leute fallen dem Feind in den Rücken!':'Der Feind fällt dir in den Rücken!',3)}
   if(steht&&vorn&&F=='wall')f*=.66;else if(steht&&F=='kreis')f*=.7;if(steht&&vorn&&F!='keil')f*=.9;
   if(m.A.pferd){const stark=(z_.art=='speer'||z_.art=='helle')&&vorn&&z_.v<30;if(m.anl>230){if(stark){f*=.55;m.hp-=(z_.art=='speer'?62:42)*(F=='kreis'?1.3:1);za(-m.s).speerstop++;if(za(-m.s).speerstop==1)sag(m.s>0?'Deine Reiter prallen auf Speere!':'Feindliche Reiter prallen auf deine Speere!',3);if(m.hp<=0)stirb(m,z_)}else{f*=m.T.form=='keil'?2.6:2;/* wer schon kämpft, wird vom Reiterangriff überrascht */if(z_.ziel&&z_.ziel!=m&&(z_.akt=='hieb'||z_.akt=='treff')&&!z_.A.weit){f*=1.6;z_.T.moral-=9;za(m.s).gebunden++}za(m.s).anprall++;z_.T.moral-=5;if(za(m.s).anprall==1)sag(m.s>0?'Deine Reiter brechen in ihre Reihe!':'Feindliche Reiter brechen in deine Reihe!',2)}}m.anl=0;if(F=='kreis'&&steht)f*=.6}
   if(m.T.ueber&&S.t-m.T.ueber<7){f*=1.35;za(m.s).falle++}}
  if(m.T.moral<24)f*=.72;if(z_.T.lock)f*=1.35;
  z_.hp-=d*f;z_.T.angriff=S.t;S.kontakt||=S.t;if(z_.hp<=0)stirb(z_,m,art);else if(z_.akt=='steh'||z_.akt=='geh'){z_.akt='treff';z_.u=0}};
 const nah=(m,r)=>{let b=null,bd=r;for(const e of S.leute)if(e.s!=m.s&&lebt(e)&&!e.T.versteckt&&!(e.T.phase=='flieht'&&m.A.weit)){const d=Math.hypot(e.x-m.x,(e.y-m.y)*1.3)+(e.an||0)*55*(e==m.ziel?.4:1)-(e==m.ziel?60:0);if(d<bd){bd=d;b=e}}return b};
 S.schritt=dt=>{if(S.ende)return;S.t+=dt;S.ton.length=0;
  for(const m of S.leute)m.an=0;for(const m of S.leute)if(lebt(m)&&m.ziel)m.ziel.an=(m.ziel.an||0)+1;
  for(const T of S.trupps){const L=da(T);T.da=L.length;if(!L.length){T.phase=T.phase=='flieht'?'flieht':'weg';continue}
   T.mx=L.reduce((a,m)=>a+m.x,0)/L.length;T.my=L.reduce((a,m)=>a+m.y,0)/L.length;let nd=1e9;for(const e of S.leute)if(e.s!=T.s&&lebt(e)&&!e.T.versteckt)nd=Math.min(nd,Math.hypot(e.x-T.mx,e.y-T.my));T.nd=nd;
   if(!T.los&&(T.wann=='sofort'||T.wann=='spaet'&&S.t>8||T.wann=='nah'&&nd<560))S.los(T);
   if(T.s<0&&T.moral<=20&&T.phase!='flieht'){T.phase='flieht';sag(name(T)+' fliehen!',3)}
   if(T.s>0&&T.moral<=24&&!T.wankt){T.wankt=1;sag(name(T)+' wanken!',2)}
   const v=L[0].A.v,geh=(x,y,k=1)=>{const dx=x-T.ax,dy=y-T.ay,l=Math.hypot(dx,dy);if(l<8)return 1;const q=Math.min(l,v*k*dt);T.ax+=dx/l*q;T.ay+=dy/l*q;return 0};
   const ho=T.s>0?1:-1;
   if(T.phase=='vor'&&nd>330)geh(T.ax+ho*400,T.ay,T.art=='reiter'?.7:1);
   if(T.phase=='oben'||T.phase=='unten'){const yy=T.phase=='oben'?-60:BH+40,hin=T.s>0?BW-300:300;if(T.ph==0&&geh(T.ax,yy))T.ph=1;if(T.ph==1&&geh(hin,yy))T.phase='vor',T.rueck=1}
   if(T.phase=='locken'){if(nd<330){T.kt+=dt;if(T.kt>2.6){T.phase='zurueck';sag(T.s>0?'Deine Reiter täuschen eine Flucht vor.':'Feindliche Reiter fliehen. Oder doch nicht?',2);
      for(const E of S.trupps)if(E.s!=T.s&&(E.phase=='halten'||E.phase=='warten')&&E.art!='bogen'&&!E.versteckt&&Math.hypot(E.mx-T.mx,E.my-T.my)<620&&zuf()<.75){E.phase='vor';E.los=1;E.lock=1;za(T.s).gelockt++;sag(E.s>0?'Deine '+E.n+' lassen sich locken!':name(E)+' laufen hinterher!',3)}}}else geh(T.ax+ho*400,T.ay,.8)}
   if(T.phase=='zurueck'){if(geh(T.x0-ho*30,T.ay)&&T.rz)T.phase='halten',T.rz=0;if(!T.rz&&T.s<0&&S.t>4&&nd<420&&Math.abs(T.ax-T.x0)<60)S.zeichen(T.s)}
  }
  /* Feind gibt sein Zeichen selbst */
  if(S.kontakt&&!S.zF&&S.t-S.kontakt>5.5){S.zF=1;S.zeichen(-1);if(S.auto)S.zeichen(1)}
  if(!S.gedraengt&&S.t>(S.kontakt?S.kontakt+26:24)){S.gedraengt=1;S.zeichen(-1);if(S.auto)S.zeichen(1);for(const T of S.trupps)if((T.s<0||S.auto)&&T.phase=='halten'&&T.art!='bogen'){T.phase='vor'}sag('Der Feind verliert die Geduld und rückt vor.',2)}
  if(S.gedraengt&&!S.letzt&&S.t>S.gedraengt+70){S.letzt=1;for(const T of S.trupps)if((T.s<0||S.auto)&&(T.phase=='halten'||T.phase=='zurueck'))T.phase='vor'}
  for(const m of S.leute){m.u+=dt;if(!lebt(m))continue;const T=m.T,A=m.A;m.kalt-=dt;m.wart-=dt;m.v=0;
   if(m.akt=='treff'&&m.u>.5){m.akt='steh';m.u=0}
   if(m.akt=='hieb'){if(!m.getan&&m.u>=A.treff){m.getan=1;const e=m.ziel;if(e&&lebt(e)){if(A.weit){const d=Math.abs(e.x-m.x)+Math.abs(e.y-m.y)*.5;S.pfeile.push({x:m.x+m.blick*70,y:m.y,x2:e.x+(z()-.5)*40,y2:e.y,t:0,T:.22+d/1150,m,e,b:m.art=='armbrust'});S.ton.push('bogen')}else if(Math.abs(e.x-m.x)<A.sep+75&&Math.abs(e.y-m.y)<70){treffer(m,e,A.dmg);S.ton.push('schlag')}}}
    if(m.u>=A.dauer){m.akt='steh';m.u=0;m.kalt=A.weit?.3+z(1.2):.25+z(.65)}continue}
   if(m.akt=='treff')continue;
   if(T.phase=='flieht'){lauf(m,m.x+(m.s>0?-400:400),m.y,A.pferd?1:1.35,dt);if(m.x>BW+260||m.x<-260)m.weg_=1;continue}
   const steht=T.phase=='halten'||T.phase=='warten',zur=T.phase=='zurueck',umweg=T.phase=='oben'||T.phase=='unten';
   if(m.wart<=0){m.wart=.3+z(.2);m.ziel=T.versteckt||zur||umweg?null:A.weit?weitZiel(m):nah(m,steht?A.sep+(T.form=='linie'?150:70):T.gedr||T.phase=='vor'?(A.pferd?620:430):420);if(!m.ziel&&!A.weit&&T.phase=='vor'&&T.nd<=335)m.ziel=nah(m,3000);if(!m.ziel&&T.phase=='vor'&&(Math.abs(T.ax-(m.s>0?BW-250:250))<200||m.s*(T.ax-BW/2)>700))m.ziel=nah(m,4000)}
   const e=m.ziel;
   if(e&&lebt(e)){const r=Math.sign(e.x-m.x)||m.blick;
    if(A.weit){m.blick=r;if(m.kalt<=0){m.akt='hieb';m.u=0;m.getan=0}else if(m.akt!='steh'){m.akt='steh';m.u=0}continue}
    const zx=e.x-r*A.sep*.95,dx=zx-m.x,dy=e.y-m.y,dran=Math.abs(e.x-m.x)<A.sep+30&&Math.abs(dy)<34;
    if(dran){m.blick=r;if(m.kalt<=0||A.pferd&&m.anl>230){m.akt='hieb';m.u=A.pferd&&m.anl>230?.45:0;m.getan=0}else if(m.akt!='steh'){m.akt='steh';m.u=0}continue}
    if(steht&&T.form!='linie'&&Math.hypot(e.x-m.x)>A.sep+80){}else{lauf(m,zx,e.y,A.pferd?1:1.12,dt,r);continue}}
   const L=T.leute,idx=m.j,o=platz(T.form,idx,T.zahl,A.pferd,zur?-T.s:T.phase=='vor'&&T.rueck?-T.s:T.s),px=T.ax+o[0],py=T.ay+o[1];
   if(Math.hypot(px-m.x,py-m.y)>14)lauf(m,px,py,A.pferd?1:1.15,dt);else{m.akt=='steh'||(m.akt='steh',m.u=0);m.blick=T.form=='kreis'?o[2]:T.rueck&&T.phase=='vor'?-T.s:T.s;if(A.pferd)m.anl=0}
  }
  /* Platz lassen */
  const L=S.leute.filter(lebt);for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=L[i],b=L[j],gx=a.A.pferd||b.A.pferd?120:52,gy=a.A.pferd||b.A.pferd?52:36,dx=b.x-a.x,dy=b.y-a.y;if(a.s==b.s&&Math.abs(dx)<gx&&Math.abs(dy)<gy){const k=(1-Math.abs(dy)/gy)*(1-Math.abs(dx)/gx)*90*dt,q=(dy||(i%2?1:-1))>0?1:-1;a.y-=q*k;b.y+=q*k}}
  for(const q of S.pfeile){q.t+=dt;if(!q.da&&q.t>=q.T){q.da=1;const w=q.e;if(lebt(w)&&Math.hypot(w.x-q.x2,(w.y-q.y2)*2)<130&&zuf()<.7){treffer(q.m,w,q.m.A.dmg,'pfeil');q.im=1}}}
  S.pfeile=S.pfeile.filter(q=>!q.im&&q.t<q.T+9);
  for(const q of S.pferde){q.v=Math.min(420,q.v+260*dt);if(S.t-q.ab>.15){q.x+=q.s*q.v*dt;q.weg+=q.v*dt}}S.pferde=S.pferde.filter(q=>q.x>-500&&q.x<BW+500);
  const n1=L.some(m=>m.s>0&&m.T.phase!='flieht'),n2=L.some(m=>m.s<0&&m.T.phase!='flieht');if(!n1||!n2||S.t>200){S.ende=n1&&!n2?1:n2&&!n1?-1:L.filter(m=>m.s>0).length>=L.filter(m=>m.s<0).length?1:-1;S.dauer=S.t}};
 function lauf(m,x,y,k,dt,r){const dx=x-m.x,dy=y-m.y,l=Math.hypot(dx,dy);if(l<2)return;let v=m.A.v*k;if(m.A.pferd)v*=l<160?.45:1;const q=Math.min(l,v*dt);m.x+=dx/l*q;m.y+=dy/l*q;m.weg+=q;m.v=q/dt;if(m.A.pferd)m.anl+=q;if(Math.abs(dx)>14)m.blick=Math.sign(dx);else if(r)m.blick=r;if(m.akt!='geh'){m.akt='geh';m.u=0}}
 function weitZiel(m){const L=[];for(const e of S.leute)if(e.s!=m.s&&lebt(e)&&!e.T.versteckt&&e.T.phase!='flieht'){const d=Math.hypot(e.x-m.x,e.y-m.y);if(d<m.A.weit)L.push([d,e])}if(!L.length)return null;if(m.ziel&&lebt(m.ziel)&&L.some(q=>q[1]==m.ziel)&&m.akt=='hieb')return m.ziel;L.sort((a,b)=>a[0]-b[0]);return L[Math.min(L.length-1,z(4)|0)][1]}
 return S}
if(typeof module!='undefined')module.exports={kampf,TAKTIK,TRUPPS,ART};
