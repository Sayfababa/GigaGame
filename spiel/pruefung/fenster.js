/* Öffnet jede Seite und jedes Fenster in allen iPhone-Größen und prüft Text, Größe, Tippflächen und Überlappung.
   Aufruf: node spiel/pruefung/fenster.js [Bilderordner] */
const {chromium}=require('playwright'),R=require('path').join(__dirname,'../..'),BILD=process.argv[2];
/* Breite, volle Höhe, Rand oben, Rand unten, Höhe in Safari (geschätzt, Leisten sichtbar) */
const GERAET={'16e':[390,844,47,34,664],'14 Pro':[393,852,59,34,660],'16 Pro':[402,874,62,34,681],'Claude-App':[393,734,0,0,600],'14 Pro Max':[430,932,59,34,740],'16 Pro Max':[440,956,62,34,763]};
const fehler=[];let zahl=0;
/* läuft in der Seite */
const messe=wurzel=>{const W=document.querySelector(wurzel),aus=[],vw=innerWidth,vh=innerHeight,cs=getComputedStyle(document.documentElement),pad=v=>parseFloat(cs.getPropertyValue(v))||0,o=pad('--oben'),u=pad('--unten');
 const sicht=e=>{const s=getComputedStyle(e);return s.display!='none'&&s.visibility!='hidden'&&e.getClientRects().length};
 const se=document.scrollingElement;if(se.scrollHeight>vh+1||se.scrollWidth>vw+1)aus.push('Seite lässt sich verschieben');
 const T=[],w=document.createTreeWalker(W,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){if(!n.data.trim()||!sicht(n.parentElement))continue;const r=document.createRange();r.selectNodeContents(n);const q=[...r.getClientRects()],e=n.parentElement,t=n.data.trim().slice(0,28);
  if(!q.length)continue;const b={l:Math.min(...q.map(x=>x.left)),r:Math.max(...q.map(x=>x.right)),o:Math.min(...q.map(x=>x.top)),u:Math.max(...q.map(x=>x.bottom))};
  if(parseFloat(getComputedStyle(e).fontSize)<15)aus.push('Schrift unter 15: '+t);if(/…|\.\.\./.test(n.data))aus.push('Auslassung: '+t);
  if(b.l<0||b.r>vw||b.o<o-1||b.u>vh-u+1)aus.push('Text außerhalb des sicheren Bereichs: '+t);
  /* Zeilenkasten ist höher als die Buchstaben, 3 Punkte Spielraum */
  for(let p=e;p&&p!=document.body;p=p.parentElement){const s=getComputedStyle(p);if(p.matches('button,.f,.fenster,.band,.name,.leise,.hinweis,#leiste>div')||s.overflow=='hidden'){const x=p.getBoundingClientRect();if(b.l<x.left-.5||b.r>x.right+.5||b.o<x.top-3||b.u>x.bottom+3)aus.push(`Text ragt aus ${p.id||p.className||p.tagName}: ${t}`)}}
  T.push({...b,t,e})}
 for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++){const a=T[i],b=T[j],x=Math.min(a.r,b.r)-Math.max(a.l,b.l),y=Math.min(a.u,b.u)-Math.max(a.o,b.o);if(x>1&&y>5)aus.push(`Texte überlappen: ${a.t} / ${b.t}`)}
 const B=[...W.querySelectorAll('button')].filter(sicht).map(e=>[e,e.getBoundingClientRect()]);
 for(const[e,r]of B){if(r.width<43.5||r.height<43.5)aus.push(`Tippfläche zu klein: ${e.id} ${r.width|0}x${r.height|0}`);if(r.top<o-.5||r.bottom>vh-u+.5||r.left<0||r.right>vw)aus.push('Knopf außerhalb: '+e.id);if(W.classList.contains('fenster')){const x=W.getBoundingClientRect();if(r.left<x.left||r.right>x.right||r.top<x.top||r.bottom>x.bottom)aus.push('Knopf ragt aus Fenster: '+e.id)}}
 for(let i=0;i<B.length;i++)for(let j=i+1;j<B.length;j++){const a=B[i][1],b=B[j][1];if(Math.min(a.right,b.right)-Math.max(a.left,b.left)>.5&&Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)>.5)aus.push(`Knöpfe überlappen: ${B[i][0].id} / ${B[j][0].id}`)}
 /* Text darf nicht unter einem fremden Knopf liegen */
 for(const t of T)for(const[e,r]of B)if(!e.contains(t.e)&&Math.min(t.r,r.right)-Math.max(t.l,r.left)>1&&Math.min(t.u,r.bottom)-Math.max(t.o,r.top)>4)aus.push(`Text unter Knopf ${e.id}: ${t.t}`);
 for(const i of W.querySelectorAll('img'))if(sicht(i)&&(!i.naturalWidth||i.clientWidth<8||i.clientHeight<8))aus.push('Bild fehlt oder ist zu klein: '+(i.alt||i.src.slice(0,30)));
 const x=W.getBoundingClientRect();if(W.classList.contains('fenster')&&(x.left-6<0||x.right+6>vw||x.top-6<o||x.bottom+6>vh-u))aus.push('Fenster ragt in den Rand');
 return{aus:[...new Set(aus)],kasten:[x.left,x.top,x.width,x.height].map(v=>+v.toFixed(1)).join(' ')}};
(async()=>{const b=await chromium.launch();
 /* alle Geräte gleichzeitig, jedes in seinem eigenen Fenster */
 const JOBS=Object.entries(GERAET).flatMap(([g,x])=>['Startbildschirm','Safari'].map(art=>[g,...x,art]));
 const einer=async([g,w,hoch,o,u,safari,art])=>{const voll=art!='Safari',h=voll?hoch:safari,ort=`${g} ${art}`;
  const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:BILD?2:1,hasTouch:true,isMobile:true}),p=await c.newPage();p.on('pageerror',e=>fehler.push(ort+': '+e.message));p.on('request',r=>{if(/^https?:/.test(r.url()))fehler.push(ort+': lädt aus dem Netz '+r.url())});
  await p.goto('file://'+R+'/proben/stilblatt.html');await p.addStyleTag({content:`:root{--oben:${voll?o:0}px!important;--unten:${voll?u:0}px!important}`});await p.evaluate(()=>document.fonts.ready);
  if(!await p.evaluate(()=>document.fonts.check('800 17px Alegreya')))fehler.push(ort+': Schrift fehlt');
  const KASTEN={},schau=async(n,q,fest)=>{await p.waitForTimeout(30);await p.evaluate(()=>Promise.all([...document.images].map(i=>i.decode().catch(()=>0))));const r=await p.evaluate(messe,q);zahl++;for(const f of r.aus)fehler.push(`${ort}, ${n}: ${f}`);if(fest){KASTEN[q]??=r.kasten;if(KASTEN[q]!=r.kasten)fehler.push(`${ort}, ${n}: Fenstergröße ändert sich ${KASTEN[q]} -> ${r.kasten}`)}
    if(BILD)await p.screenshot({path:`${BILD}/${g}_${art}_${n}.png`.replace(/ /g,'-')})};
  const tipp=async id=>{await p.tap('#'+id)};
  await schau('Figuren','#app');for(const f of['gruen','blau','ocker'])await tipp('farbe-'+f);await schau('Figuren-ocker','#app');
  await tipp('s-gebaeude');await schau('Gebaeude','#app');await tipp('winter');await schau('Gebaeude-Winter','#app');await tipp('sommer');
  await tipp('s-waren');await schau('Waren','#app');await tipp('s-fenster');
  for(const l of['kurz','lang']){await tipp(l);await schau('Fenster-'+l,'#app');
   await tipp('auf-blatt');for(const r of[0,1]){await tipp('b-reiter'+r);for(let s=1;;s++){await schau(`Blatt-${l}-${r+1}-${s}`,'#blatt',1);if(await p.isDisabled('#b-weiter'))break;await tipp('b-weiter')}}
   await tipp('b-ja');await schau(`Folge-${l}`,'#meldung',1);await tipp('meldung');
   await tipp('auf-karte');await schau('Karte-'+l,'#karte',1);const n=await p.locator('[data-antwort]').count();
   for(let i=0;i<n;i++){if(i)await tipp('auf-karte');await tipp('k-'+i);await schau(`Antwort-${l}-${i+1}`,'#meldung',1);const frei=await p.evaluate(()=>{const m=document.querySelector('#meldung').getBoundingClientRect(),l=document.querySelector('#leiste').getBoundingClientRect(),s=document.querySelector('.szene').getBoundingClientRect();return m.top-6>=l.bottom-1&&m.bottom+6<=s.bottom+1});if(!frei)fehler.push(ort+': Meldung verdeckt Vorräte oder Knöpfe');await tipp('meldung')}
   await tipp('auf-meldung');await schau('Meldung-'+l,'#meldung',1);await tipp('meldung')}
  const lg=await p.evaluate(()=>{const{GRENZE:G,TEXT}=__pruef,a=[],pr=(k,s)=>{if(s.length>G[k])a.push(`zu lang (${k} ${s.length}/${G[k]}): ${s}`)};let mx={};const z=(k,s)=>{pr(k,s);mx[k]=Math.max(mx[k]||0,s.length)};for(const t of TEXT){z('titel',t.blatt.titel);t.blatt.reiter.forEach(r=>z('reiter',r));z('knopf',t.blatt.knopf);z('meldung',t.blatt.folge);z('meldung',t.meldung);z('name',t.karte.name);z('frage',t.karte.frage);t.karte.antwort.forEach(x=>{z('antwort',x[0]);z('folge',x[1])})}for(const k in G)if(mx[k]<G[k]*.85)a.push(`Grenze ${k} nicht ausgereizt: ${mx[k]}/${G[k]}`);return a});if(g=='14 Pro'&&voll)fehler.push(...lg);
  await c.close()};
 await Promise.all([0,1,2,3].map(async k=>{for(let i=k;i<JOBS.length;i+=4)await einer(JOBS[i])}));
 {const c=await b.newContext({viewport:{width:852,height:393},isMobile:true}),p=await c.newPage();await p.goto('file://'+R+'/proben/stilblatt.html');if(!await p.isVisible('#quer'))fehler.push('Querformat: Hinweis fehlt');if(BILD)await p.screenshot({path:BILD+'/quer.png'});await c.close()}
 await b.close();const F=[...new Set(fehler)];console.log(`${zahl} Ansichten geprüft, ${F.length} Fehler`);F.slice(0,60).forEach(f=>console.log(' -',f));process.exit(F.length?1:0)})();
