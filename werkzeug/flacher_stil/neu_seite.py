import re
s=open('waffen.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
s=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Rüstkammer für mittelalterliche Spielfiguren in sauberem Vektorstil. Neunzehn fertige Krieger aus fünf Truppengattungen und vier Sonderfiguren, dazu Helm, Rumpf, Arme, Beine, Schild, Rücken und Schärpe einzeln zum Wechseln. Die Kämpfer stehen, gehen, greifen an, fallen, duellieren sich oder treten alle zusammen zur Heerschau an.">',s)
r("#m{grid-template-columns:repeat(6,1fr)}#m button{grid-column:span 2}#m button:nth-child(n+4){grid-column:span 3}#s{grid-template-columns:repeat(4,1fr)}","#m{grid-template-columns:repeat(3,1fr)}#w{grid-template-columns:repeat(6,1fr)}#w button{grid-column:span 2}#w button:nth-child(n+4){grid-column:span 3}#s{grid-template-columns:repeat(3,1fr)}#x{grid-template-columns:repeat(2,1fr)}h2{font:600 19px/1.1 'Alegreya',Georgia,serif;color:#e2cf9f;margin:8px 0 -4px;width:100%;max-width:560px}")
r("#k button:first-child{grid-column:1/-1}","#k button:last-child{grid-column:1/-1}")
r('<nav><div id="s"></div><div id="k"></div><div id="m"></div><div id="f"></div>','<nav><div id="m"></div><h2>Truppe</h2><div id="w"></div><div id="s"></div><h2>Besondere Krieger</h2><div id="x"></div><h2>Farbe des Herrschers</h2><div id="f"></div><h2>Einzelne Teile</h2><div id="k"></div><button id="wu">Würfeln</button>')
r("nav div{","#wu{width:100%;max-width:560px}nav div{")
a=s.index("const WAHL={waffe:");b=s.index("const dreh=")
s=s[:a]+"""const WAHL={kopf:['Helm',['Bundhaube','Strohhut','Kapuze','Eisenhut','Kettenhaube','Nasalhelm','Schaller','Schaller mit Bart','Hundsgugel','Topfhelm','Beckenhaube','Kronenhelm']],
 rumpf:['Rumpf',['Gambeson','Wollkittel','Lederwams','Steppjacke','Kettenhemd','Wappenrock','Brigantine','Lederbrigantine','Schuppenpanzer','Halbharnisch','Ritterrock','Plattenharnisch','Königsharnisch']],
 arm:['Arme',['Stoffärmel','Lederarmschutz','Ärmel, Handschuhe','Kettenärmel','Kette und Platte','Plattenarme','Königliche Arme']],
 bein:['Beine',['Wollhose','Lederstiefel','Wickelbinden','Kette und Knie','Halbe Schienen','Plattenbeine','Königliche Beine']],
 schild:['Schild',['Rundschild','Buckler','Langschild','Wappenschild','Ohne']],ruecken:['Rücken',['Ohne','Umhang','Pavese']],schaerpe:['Schärpe',['Ohne','Umgelegt']]};
const TK=Object.keys(WAHL),tr=(n,kopf,rumpf,arm,bein,schild,ruecken,schaerpe,waffe)=>({n,kopf,rumpf,arm,bein,schild,ruecken,schaerpe,waffe});
/* Je Truppengattung drei Stufen */
const TRUPPE=[[tr('Dorfwehr',0,0,0,0,0,0,1,0),tr('Waffenknecht',4,5,3,3,2,0,0,0),tr('Ritter',9,10,5,5,3,1,0,0)],
[tr('Landwehr',1,1,0,2,0,0,0,1),tr('Speerknecht',3,4,3,1,2,0,1,1),tr('Schwerer Speer',8,6,4,4,3,0,0,1)],
[tr('Stadtwache',3,0,0,1,4,0,1,2),tr('Hellebardier',6,6,3,3,4,0,0,2),tr('Harnischwache',7,11,5,5,4,0,1,2)],
[tr('Jäger',2,1,1,0,4,0,0,3),tr('Bogenschütze',6,3,1,1,4,0,0,3),tr('Meisterschütze',4,6,3,3,4,0,0,3)],
[tr('Armbruster',0,3,0,0,4,0,0,4),tr('Söldnerschütze',3,5,3,1,4,0,0,4),tr('Pavesenträger',10,9,4,4,4,2,0,4)]];
const SONDER=[tr('Räuber',2,2,0,2,1,0,0,0),tr('Söldner',3,7,2,1,4,0,0,2),tr('Leibwache',5,8,4,4,2,1,0,1),tr('Herrscher',11,12,6,6,3,1,0,0)];
const ALLE=[...TRUPPE.flat(),...SONDER];
const zufall=()=>{const o={};for(const k of TK)o[k]=M.random()*WAHL[k][1].length|0;return o};
let klasse=0,kleid={...TRUPPE[0][2]},feind={...TRUPPE[0][1]};
"""+s[b:]
r("schild=()=>!Q.beide&&K.schild<3&&mal(","schild=()=>!Q.beide&&K.schild<4&&mal(")
r(" if(K.schild==0)schild();"," const alles=()=>{if(K.ruecken)mal('ruecken'+K.ruecken,J.huefte,h.ko*(K.ruecken==1?.4:1),K.ruecken==1?h.rock*1.6+.06:0);")
r("a==3?(x(),y()):(y(),x())};\n const schild","(x(),y())};\n const schild");r("a==3?(x(),y()):(y(),x())};\n if(!Q.beide)","(x(),y())};\n if(!Q.beide)")
r("if(l==1)x();mal(","if(l<4)x();mal(");r("y();if(l>1)x()}","y();if(l>3)x()}")
r(" if(K.schild>0)schild();"," schild();")
r(" if(gel){"," };RAND=1;alles();RAND=0;alles();\n if(gel){");r("let farbe='rot'","let RAND=0,farbe='rot'")
r("e=P.f?n+'_'+f:n,i=IM[o.fern?e+'_fern':e]","e=RAND?n+'_rand':P.f?n+'_'+f:n,i=IM[!RAND&&o.fern?e+'_fern':e]")
r("const o=wer","const o=wer",0)
# Bogen: Sehne im Umrissdurchgang weglassen
r("const seil=(...q)=>{","const seil=(...q)=>{if(RAND)return;")
r("if(modus=='stehen')h=","if(modus=='heer'){heerschau();return}\n if(modus=='stehen')h=")
r("let ev=0;\nfunction bild","""let ev=0;
/* Alle Krieger zusammen, so klein wie später auf dem Schlachtfeld */
function heerschau(){const n=ALLE.length,sp=W>700?7:5,ze=M.ceil(n/sp),z=M.min(W/(sp*150+40),(H-16)/(ze*215+30)),bx=M.min(W/sp,190*z);
 c.fillStyle='rgba(106,76,44,.1)';for(let i=0;i<n;i++){const y=i/sp|0,x=i%sp,an=M.min(sp,n-y*sp);
  figur(halt(stehen(T+i*1.7),ALLE[i].waffe),farbe,1,W/2+(x-(an-1)/2)*bx-8*z,H-12-(ze-1-y)*215*z-14*z,z,{u:9,flug:0},ALLE[i])}}
function bild""")
r("const MO={","const MO={heer:'Heerschau',")
a=s.index("$('s').innerHTML=");b=s.index("$('m').onclick")
s=s[:a]+"""$('w').innerHTML=WA.map((v,i)=>`<button data-w="${i}">${v.n}</button>`).join('');
$('x').innerHTML=SONDER.map((v,i)=>`<button data-x="${i}">${v.n}</button>`).join('');
$('k').innerHTML=TK.map(k=>`<button data-k="${k}"><small>${WAHL[k][0]}</small><span></span></button>`).join('');
const nimm=(K,F)=>{const w=kleid.waffe;kleid={...K};feind={...F,waffe:kleid.waffe};if(modus=='heer'||w!=kleid.waffe)setz(modus=='heer'?'stehen':modus);malK()};
const stufe=i=>nimm(TRUPPE[klasse][i],TRUPPE[klasse][i?i-1:1]);
$('w').onclick=e=>{const i=e.target.dataset.w;if(i===undefined)return;const st=M.max(0,TRUPPE.flat().findIndex(t=>t.n==kleid.n))%3;klasse=+i;if(modus=='stehen'||modus=='gehen'||modus=='heer')modus='hieb',t0=T;stufe(st)};
$('s').onclick=e=>{const i=e.target.dataset.s;if(i!==undefined)stufe(+i)};
$('x').onclick=e=>{const i=e.target.dataset.x;if(i!==undefined)nimm(SONDER[i],SONDER[(+i+1)%4])};
$('wu').onclick=()=>nimm({...zufall(),waffe:kleid.waffe},zufall());
$('k').onclick=e=>{const b=e.target.closest('button');if(b){const k=b.dataset.k;kleid[k]=(kleid[k]+1)%WAHL[k][1].length;if(modus=='heer')setz('stehen');malK()}};
function malK(){klasse=kleid.waffe;const an=(q,f)=>document.querySelectorAll(q).forEach((b,i)=>b.setAttribute('aria-pressed',modus!='heer'&&f(i))),gl=t=>t.waffe==kleid.waffe&&TK.every(k=>t[k]==kleid[k]||k=='schild'&&WA[kleid.waffe].beide);
 $('s').innerHTML=TRUPPE[klasse].map((v,i)=>`<button data-s="${i}">${v.n}</button>`).join('');
 an('[data-w]',i=>i==klasse);an('[data-s]',i=>gl(TRUPPE[klasse][i]));an('[data-x]',i=>gl(SONDER[i]));
 document.querySelectorAll('[data-k]').forEach(b=>{const k=b.dataset.k,zu=k=='schild'&&!!WA[kleid.waffe].beide;b.disabled=zu;b.lastChild.textContent=zu?'Beide Hände belegt':WAHL[k][1][kleid[k]]});
 document.querySelectorAll('[data-m]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m==modus));document.querySelectorAll('[data-f]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.f==farbe))}
"""+s[b:]
r("rot:['Rot','#a8392a'],gruen:['Grün','#50683a'],blau:['Blau','#3d5a80'],ocker:['Ocker','#8a5f1c']","rot:['Rot','#8a3527'],gruen:['Grün','#55643c'],blau:['Blau','#3f5874'],ocker:['Ocker','#87601f']")
r("if(!ruhig)setz('gehen')","setz('heer')")
r("window.__k=(k,g)=>{kleid={...kleid,...k};feind.waffe=kleid.waffe;","window.__alle=ALLE;window.__k=(k,g)=>{kleid={...kleid,...k};feind.waffe=kleid.waffe;")
open('neu.html','w').write(s)
s=open('neu.html').read()
r("const beug=(S,T,f)=>{","const beug=(S,T,f,g=1)=>{");r("return[S[0]+(e[0]*z-e[1]*k)*q,S[1]+(e[1]*z+e[0]*k)*q]}","return[S[0]+(e[0]*z-e[1]*k*g)*q,S[1]+(e[1]*z+e[0]*k*g)*q]}")
r("J.ell2=beug(J.schild,F,FERN)}","J.ell2=beug(J.schild,F,FERN,w==2?zw(-14,14,F[0]-J.schild[0])*2-1:1)}")
open('neu.html','w').write(s)
s=open('neu.html').read()
r("#x{grid-template-columns:repeat(2,1fr)}","#s button{font-size:15px;padding:6px 2px}#x{grid-template-columns:repeat(2,1fr)}")
open('neu.html','w').write(s)
