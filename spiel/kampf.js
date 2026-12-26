/* Schlacht: drei Abschnitte und Reserve, Runde fuer Runde. Alles rechenbar ohne Bild. */
(function(W){
const TYP={speer:{n:'Speere',hp:10,a:2,s:0,kg:12,ke:0,ko:1},schwert:{n:'Schwerter',hp:14,a:3.1,s:0,kg:20,ke:6,ko:1.75},bogen:{n:'Bögen',hp:8,a:1.1,s:1.75,kg:16,ke:0,ko:1.2},reiter:{n:'Reiter',hp:17,a:3.4,s:0,kg:38,ke:8,ko:2.4}};
const KONTER={speer:{reiter:1.8},reiter:{bogen:1.8,schwert:1.1},schwert:{speer:1.6},bogen:{schwert:1.2,speer:1.1}};
const HALT={A:'Angreifen',H:'Halten',L:'Lauern',W:'Ausweichen'};
const NAH={A:{A:1.2,H:.9,L:.7,W:.45},H:{A:1.2,H:.5,L:.3,W:.2},L:{A:2.05,H:.2,L:.1,W:.2},W:{A:.45,H:.25,L:.1,W:.05}};
const FERN={A:.6,H:1,L:.7,W:1.25},TREFF={A:1,H:.7,L:.8,W:.8};
const LAND={offen:{n:'Offenes Feld',t:'Platz für alle. Reiter sind stark.',b:13,f:1,r:1.15},wald:{n:'Wald',t:'Pfeile treffen schlecht, Lauern wirkt stärker, Reiter sind schwach.',b:11,f:.6,r:.65,l:1.3},huegel:{n:'Hügel',t:'Der Verteidiger schießt weiter und steht höher.',b:12,f:1,r:.9,h:1.18},bruecke:{n:'Brücke',t:'Nur wenige kämpfen zugleich. Masse zählt kaum.',b:6,f:1.1,r:.8},furt:{n:'Furt',t:'Wer angreift, steht im Wasser und steckt mehr ein.',b:9,f:1,r:.75,w:1.2},mauer:{n:'An der Mauer',t:'Der Verteidiger steht oben. Leitern und Ramme brauchen Zeit.',b:12,f:1,r:.4}};
const WETTER={klar:{n:'Klar',f:1,r:1},regen:{n:'Regen',f:.6,r:.8},nebel:{n:'Nebel',f:.75,r:1,l:1.25},schnee:{n:'Schnee',f:.85,r:.7}};
const ORT=['Links','Mitte','Rechts','Reserve'];
/* Taktiken: verteilung je Typ auf Abschnitte, Haltung je Phase, Regeln wenn-dann */
const TAKTIK={
schildwall:{n:'Schildwall',h:'Hastings 1066: Schild an Schild auf dem Hügel.',v:{speer:[1,1,1,1],schwert:[0,1,0,1],bogen:[1,1,1,0],reiter:[0,0,0,1]},p:[['H','H','H'],['H','H','H'],['H','A','H']],r:[['wankt','reserve']]},
zange:{n:'Zange',h:'Cannae 216 v. Chr.: Die Mitte gibt nach, die Flügel schließen sich.',v:{speer:[1,2,1,0],schwert:[2,0,2,0],bogen:[0,2,0,0],reiter:[1,0,1,0]},p:[['H','W','H'],['A','H','A'],['A','H','A']],r:[['muede','halten']]},
flucht:{n:'Falsche Flucht',h:'Bei Hastings überliefert: weichen, bis der Feind nachläuft, dann umdrehen.',v:{speer:[1,2,1,0],schwert:[0,1,0,1],bogen:[1,1,1,0],reiter:[1,0,1,0]},p:[['W','W','W'],['H','L','H'],['A','A','A']],r:[['feindlauert','ausweichen'],['muede','halten']]},
keil:{n:'Keil',h:'Alle Kraft auf einen Punkt.',v:{speer:[1,0,1,0],schwert:[0,3,0,0],bogen:[1,1,1,0],reiter:[0,2,0,0]},p:[['H','A','H'],['H','A','H'],['A','A','A']],r:[['muede','halten']]},
pfeile:{n:'Pfeile und Pfähle',h:'Crécy 1346: Der Feind läuft in den Beschuss.',v:{speer:[1,2,1,0],schwert:[0,0,0,1],bogen:[1,2,1,0],reiter:[0,0,0,1]},p:[['H','W','H'],['H','H','H'],['H','H','H']],r:[['wankt','reserve'],['feindwankt','angreifen']]}};
const WENN={wankt:'Ein Abschnitt wankt',muede:'Ein Abschnitt ist müde',feindwankt:'Der Feind wankt',feindlauert:'Der Feind lauert',flanke:'Der Nachbar ist gebrochen'},DANN={reserve:'Reserve dorthin',halten:'dort halten',angreifen:'dort angreifen',ausweichen:'dort ausweichen'};
function verteilen(tr,v){const z={};tr.forEach(t=>{const w=v[t.typ]||[1,1,1,0];z[t.typ]=z[t.typ]||[0,0,0,0];let b=0,bw=-1;for(let i=0;i<4;i++){const q=w[i]/(z[t.typ][i]+1);if(w[i]&&q>bw){bw=q;b=i}}t.ab=b;z[t.typ][b]++});
 for(let i=0;i<3;i++)if(!tr.some(t=>t.ab==i&&t.n>0)){const zahl=[0,1,2,3].map(j=>tr.filter(t=>t.ab==j).length),q=zahl.indexOf(Math.max(...zahl));if(zahl[q]>1)tr.find(t=>t.ab==q).ab=i}return tr}
/* Seite: {name,tr:[{typ,n,rang,krieg,ab}],moral,taktik,art} */
function neu(a,b,o={}){const s=[a,b].map((x,i)=>({name:x.name,tr:x.tr.map(t=>({rang:0,krieg:0,ab:1,...t,n0:t.n})),moral:[0,0,0].map(()=>Math.min(100,(x.moral||70))),mued:[0,0,0],boden:[0,0,0],brach:[0,0,0],h:['H','H','H'],vor:['','',''],taktik:x.taktik||TAKTIK.schildwall,art:x.art||'',bonus:x.bonus||1,form:.9+(o.rnd||Math.random)()*.2}));
 const k={s,land:o.land||'offen',wetter:o.wetter||'klar',vert:o.vert??-1,mauer:o.mauer||0,mauer0:o.mauer||0,geraet:o.geraet||0,runde:0,log:[],ende:null};s.forEach((x,i)=>{if(!x.fest&&!(i?b:a).gestellt)verteilen(x.tr,x.taktik.v)});absicht(k,1,o.rnd||Math.random);absicht(k,0,o.rnd||Math.random);return k}
const phase=k=>k.runde<3?0:k.runde<7?1:2;
const zahl=(x,i,f)=>x.tr.reduce((z,t)=>z+(t.ab==i&&(!f||f(t))?t.n:0),0);
/* Was ein Heer nach Taktik und Regeln in der naechsten Runde tun will */
function absicht(k,w,rnd){const x=k.s[w],y=k.s[1-w],p=[...x.taktik.p[phase(k)]];
 for(let i=0;i<3;i++){const g=y.h[i];let m='';for(const[we,da]of x.taktik.r||[]){const ja=we=='wankt'?x.moral[i]<38&&!x.brach[i]:we=='muede'?x.mued[i]>55:we=='feindwankt'?y.moral[i]<35:we=='feindlauert'?g=='L':x.brach[(i+1)%3]||x.brach[(i+2)%3];if(ja){if(da=='reserve'){if(!m)schicken(k,w,i)}else{p[i]={halten:'H',angreifen:'A',ausweichen:'W'}[da];break}}}
  if(x.mued[i]>80&&p[i]=='A')p[i]='H';if(w==1&&x.art&&rnd()<.12)p[i]='AHLW'[rnd()*4|0]}
 if(w==0)x.plan=p;x.h=p;return p}
function schicken(k,w,i){const t=k.s[w].tr.find(t=>t.ab==3&&t.n>0);if(!t)return false;t.ab=i;t.frisch=1;k.s[w].moral[i]=Math.min(100,k.s[w].moral[i]+14);if(k.s[w].brach[i]&&k.s[w].moral[i]>22)k.s[w].brach[i]=0;k.log.push(`${w?'Der Feind schickt':'Ihr schickt'} die Reserve (${TYP[t.typ].n}) nach ${ORT[i].toLowerCase()}.`);return true}
function runde(k,befehl,rnd=Math.random){if(k.ende)return k;const L=LAND[k.land],We=WETTER[k.wetter];k.log=[];if(befehl)k.s[0].h=[...befehl];
 const alt=k.s.map(x=>({h:[...x.h],n:[0,1,2].map(i=>zahl(x,i)),b:[...x.brach]})),sch=[[0,0,0],[0,0,0]],fl=[[0,0,0],[0,0,0]];
 for(let i=0;i<3;i++)for(const w of[0,1]){const x=k.s[w],y=k.s[1-w],h=x.h[i],g=y.h[i],me=x.tr.filter(t=>t.ab==i&&t.n>0);if(!me.length)continue;
  let ziel=i,flanke=1;if(alt[1-w].n[i]<.5||(alt[1-w].b[i]&&h=='A')){const j=[1,0,2].filter(j=>j!=i&&Math.abs(j-i)==1&&alt[1-w].n[j]>.5)[0];if(alt[1-w].n[i]<.5){if(j===undefined)continue;ziel=j;flanke=1.5;fl[1-w][j]++}}
  const feind=y.tr.filter(t=>t.ab==ziel&&t.n>0),fn=feind.reduce((z,t)=>z+t.n,0);if(!fn)continue;const kont=t=>feind.reduce((z,u)=>z+(KONTER[t.typ][u.typ]||1)*u.n,0)/fn;
  let breite=L.b*(h=='A'?1.3:1);if(k.mauer&&w!=k.vert)breite*=1-.1*k.mauer;let platz=breite,nah=0,fern=0;
  for(const t of me.slice().sort((a,b)=>TYP[b.typ].a-TYP[a.typ].a)){const T=TYP[t.typ],q=(1+.09*t.rang)*(1+.035*t.krieg)*(t.zug&&t.zug==h?1.14:1)*x.bonus,re=t.typ=='reiter'?L.r*We.r*(h=='A'?1.15:.8):1,sp=t.typ=='speer'&&h=='H'?1.12:1;
   if(T.s)fern+=Math.min(t.n,16)*T.s*q*kont(t)*L.f*We.f*(L.h&&w==k.vert?1.25:1);else{const m=Math.min(t.n,platz);platz-=m;nah+=m*T.a*q*re*sp*kont(t)}}
  const lau=h=='L'?(x.vor[i]=='L'?.65:1)*(L.l||1)*(We.l||1):1,gg=y.h[ziel];let d=nah*NAH[h][gg]*lau*flanke+fern*FERN[h]*TREFF[gg];
  if(L.h&&w==k.vert)d*=L.h;if(k.mauer&&w==k.vert)d*=1+.07*k.mauer;if(L.w&&h!='A'&&gg=='A')d*=L.w;if(k.mauer&&w!=k.vert)d*=1-.06*k.mauer;
  d*=1-x.mued[i]*.0045;if(x.sturm===i){d*=1.9;x.sturm=null}if(x.brach[i])d*=.45;else if(x.moral[i]<35)d*=.85;d*=.86+rnd()*.28;sch[1-w][ziel]+=d*.43*x.form;}
 for(const w of[0,1]){const x=k.s[w],y=k.s[1-w];for(let i=0;i<3;i++){const n=alt[w].n[i];if(n>.01){let rest=sch[w][i],tot=0;const me=x.tr.filter(t=>t.ab==i&&t.n>0);for(const t of me){const v=Math.min(t.n,rest*(t.n/n)/TYP[t.typ].hp);t.n-=v;if(t.n<.5)t.n=0;tot+=v}
   const an=tot/n;x.verl=(x.verl||0)+tot;x.moral[i]-=an*95+fl[w][i]*9;const an2=sch[1-w][i];if(an2>sch[w][i]*1.25)x.moral[i]+=3;if(x.h[i]=='A'&&y.h[i]=='H'&&an2>sch[w][i])y.moral[i]-=4}
  if(x.h[i]=='A')x.mued[i]=Math.min(100,x.mued[i]+17);else x.mued[i]=Math.max(0,x.mued[i]-(x.h[i]=='H'?9:x.h[i]=='L'?12:6));
  x.boden[i]+=x.h[i]=='W'&&y.h[i]=='A'?-1:x.h[i]=='A'&&y.h[i]=='W'?1:0;if(x.boden[i]<=-4&&!x.brach[i]){x.moral[i]-=25;x.boden[i]=-1;k.log.push(`${ORT[i]}: ${w?'Der Feind ist':'Ihr seid'} zu weit zurückgewichen.`)}
  if(!x.brach[i]&&(x.moral[i]<=15||(alt[w].n[i]>.5&&zahl(x,i)<.5))){x.brach[i]=1;for(const j of[i-1,i+1])if(j>=0&&j<3)x.moral[j]-=9;for(let j=0;j<3;j++)y.moral[j]=Math.min(100,y.moral[j]+5);k.log.push(w?`${ORT[i]}: Der Feind bricht!`:`${ORT[i]}: Eure Leute wanken und halten kaum noch.`)}
  if(fl[w][i])k.log.push(`${ORT[i]}: ${w?'Ihr fallt dem Feind':'Der Feind fällt Euch'} in die Seite.`)}}
 for(let i=0;i<3;i++){const[a,b]=[alt[0].h[i],alt[1].h[i]];if(alt[0].n[i]>.5&&alt[1].n[i]>.5){if(a=='L'&&b=='A')k.log.push(`${ORT[i]}: Der Feind läuft in Euren Hinterhalt.`);if(b=='L'&&a=='A')k.log.push(`${ORT[i]}: Ihr lauft in einen Hinterhalt.`);if(a=='A'&&b=='W')k.log.push(`${ORT[i]}: Der Feind weicht aus, Eure Leute laufen ins Leere.`)}}
 if(k.mauer>0&&k.geraet){k.mauer=Math.max(0,k.mauer-k.geraet*(.12+rnd()*.1));if(k.mauer<.35){k.mauer=0;k.log.push('Die Mauer hat eine Bresche.')}}
 k.runde++;const aus=w=>{const x=k.s[w];return[0,1,2].every(i=>x.brach[i]||zahl(x,i)<.5)};const a=aus(0),b=aus(1);
 if(a||b)k.ende=a&&b?(kraft(k,0)>=kraft(k,1)?'sieg':'niederlage'):b?'sieg':'niederlage';else if(k.runde>=16)k.ende=k.vert==0?'sieg':k.vert==1?'niederlage':kraft(k,0)/kraft0(k,0)>kraft(k,1)/kraft0(k,1)?'sieg':'niederlage';
 k.s.forEach(x=>x.vor=[...x.h]);if(!k.ende){absicht(k,1,rnd);absicht(k,0,rnd)}return k}
const kraft=(k,w)=>k.s[w].tr.reduce((z,t)=>z+t.n*TYP[t.typ].ko*(1+.09*t.rang),0),kraft0=(k,w)=>k.s[w].tr.reduce((z,t)=>z+t.n0*TYP[t.typ].ko*(1+.09*t.rang),0);
/* Zeichen: einmal je Schlacht. sammeln = Moral, sturm = eine Runde doppelte Wucht */
function zeichen(k,art,i){if(k.zeichen)return false;k.zeichen=1;const x=k.s[0];if(art=='sammeln'){for(let j=0;j<3;j++){x.moral[j]=Math.min(100,x.moral[j]+(j==i?30:12));x.mued[j]=Math.max(0,x.mued[j]-25)}if(x.moral[i]>22)x.brach[i]=0;k.log.push('Euer Banner geht hoch, die Leute sammeln sich.')}else{x.sturm=i;k.log.push('Euer Horn ruft zum Sturm.')}return true}
/* Kluge Befehle: antwortet auf das, was der Feind vorhat */
function klug(k){const x=k.s[0],y=k.s[1];if(!k.zeichen){const i=[0,1,2].find(i=>x.moral[i]<34&&zahl(x,i)>2);if(i!==undefined)zeichen(k,'sammeln',i)}for(let i=0;i<3;i++)if((x.moral[i]<42||x.brach[i])&&zahl(x,i)>0)schicken(k,0,i);
 return[0,1,2].map(i=>{const g=y.h[i],me=zahl(x,i),fe=zahl(y,i);if(fe<.5)return'A';if(y.brach[i]||y.moral[i]<28)return x.mued[i]>75?'H':'A';if(g=='A')return x.vor[i]!='L'||(LAND[k.land].l||1)>1?'L':'H';if(g=='W')return x.mued[i]<30&&y.boden[i]<=-2?'A':'H';if(g=='L')return zahl(x,i,t=>TYP[t.typ].s)?'W':'H';
  return x.mued[i]<45&&me>fe*1.15?'A':zahl(x,i,t=>TYP[t.typ].s)>fe*.2&&x.boden[i]>-3?'W':'H'})}
function durch(k,wie,rnd=Math.random){while(!k.ende)runde(k,wie=='klug'?klug(k):null,rnd);return k}
function aussicht(mach,rnd,n=40){let s=0;for(let i=0;i<n;i++)if(durch(mach(),'',rnd).ende=='sieg')s++;const q=s/n;return{q,wort:q>.88?'sicher':q>.65?'gut':q>.38?'offen':q>.12?'schlecht':'aussichtslos'}}
W.K={TYP,KONTER,HALT,LAND,WETTER,ORT,TAKTIK,WENN,DANN,neu,runde,durch,klug,zeichen,schicken,zahl,kraft,kraft0,aussicht,verteilen,phase,absicht};
})(typeof window=='undefined'?globalThis:window);
