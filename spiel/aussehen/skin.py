"""Zieht dem Spiel das Aussehen an: ui_basis.html + haut.css + feld.js + klang.js -> ui.html. Danach bau.py."""
import base64
s=open('ui_basis.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
b64=lambda f:base64.b64encode(open(f,'rb').read()).decode()
import re,os
css=open('haut.css').read()+open('fenster.css').read()
for k,f in(('@FK@','fk.woff2'),('@FN@','fk4.woff2'),('@F4@','f4.woff2'),('@F7@','f7.woff2'),('@PG@','perg.webp')):css=css.replace(k,b64(f))
W='data:image/webp;base64,';css=css.replace('@WI@',W+b64('wiese.webp')).replace('@RA@',W+b64('ranke.webp'))
namen=sorted(set(re.findall(r'url\(@(w_\w+)@\)',css)))
css=':root{'+''.join(f"--{n}:url(data:image/webp;base64,{b64(n+'.webp')});" for n in namen)+'}'+re.sub(r'url\(@(w_\w+)@\)',r'var(--\1)',css)
r('</style></head>',css+'</style></head>')
r('<div id="o"><div id="r"></div></div>','<div id="o"><div id="r"></div><div id="jw"></div></div>');r('<div id="l"></div>','<div id="fx"></div><div id="l"></div>')
# Symbole etwas groesser, weil sie jetzt in Kacheln sitzen
r("const ic=(n,g=22,st='')=>{const x=IC[n];","const ic=(n,g=22,st='')=>{const x=IC[n];if(BIL[n])return bil(BIL[n],Math.round(g*(innerHeight<=640?1:g>=40?1.1:innerHeight<=700?1.15:1.3)),st);if(KLEINB[n]&&g<22)return bil(KLEINB[n],g+3,st);if(PIC[n])return pic(n,PIC[n],g*(innerHeight>640?1.4:1.2));if(g>=20&&g<44&&innerHeight>640)g+=2;")
# Schlacht
a=s.index("function kaS(){");b=s.index("const zieh=",a);c=s.index("function endeS(",b)
alt=s[a:b];q=alt.index('<div class="q d">${kn(`Reserve');unten=alt[q:].replace('<div class="q d">${kn(`Reserve','<div class="q d bz">${kn(`Reserve',1).replace("seit(0,3).replace(/<br>/g,', ')","seit3")
s=s[:a]+"""const KH={A:'Angriff',H:'Halten',L:'Lauern',W:'Weichen'};
function kaS(){const b=B,sicht=s.kampf.wissen,seit3=b.s[0].tr.filter(t=>t.ab==3&&t.n>0).map(t=>Math.ceil(t.n)+' '+K.TYP[t.typ].n).join(', ')||'leer';if(!bef)bef=[...b.s[0].plan||b.s[0].h];
 return`<div class="kk0"><h2>Runde ${b.runde+1} von 16<span class="k">${K.LAND[b.land].n}, ${K.WETTER[b.wetter].n}${b.mauer>0?`, Mauer ${Math.ceil(b.mauer)}`:''}</span></h2>${kn(['','Ruhig','Schnell','Sofort'][lm.tempo||1],()=>{lm.tempo=(lm.tempo||1)%3+1;lsp();mal()},'" aria-label="Tempo')}${kn(lm.ton===0?'Ton aus':'Ton an',()=>{lm.ton=lm.ton===0?1:0;lsp();mal()})}</div>
 <div id="bw"><canvas id="bf"></canvas>${[0,1].map(w=>[0,1,2].map(i=>`<div class="hu e${w}" id="hu${w}${i}" data-m="${Math.max(0,b.s[w].moral[i])}" style="top:calc(${i*33.33}% + 4px)">${hudT(b,w,i)}</div>`).join('')).join('')}<div id="bruf"></div></div>
 <div class="bg"><span></span>${Object.values(KH).map(x=>`<span class="sp">${x}</span>`).join('')}<span class="sp">Feind</span>${[0,1,2].map(i=>{const ab=sicht==2||(sicht==1&&i==1),leer=K.zahl(b.s[1],i)<.5,g=b.s[1].h[i];return`<b>${K.ORT[i]}</b>${'AHLW'.split('').map(h=>kn(ic(h,30),()=>{bef[i]=h;mal()},(bef[i]==h?'an':'')+`" data-o="${h}${i}" aria-label="${K.ORT[i]} ${KH[h]}`)).join('')}<span class="fw" aria-label="Feind will ${leer?'nichts':ab?KH[g]:'unbekannt'}">${leer?'–':ab?ic(g,28):'?'}</span>`}).join('')}</div>
 """+unten+"""
const TEMPO=()=>FX?[0,1,2.2,0][lm.tempo||1]:0;let FX=1;
const spielt=(t,f)=>{$('a').classList.add('spielt');$('l').className='';$('u').innerHTML=`<button class="h v" id="vs">${t}</button>`;$('vs').onclick=f;spk()};
const nachR=()=>{$('a').classList.remove('spielt');bef=null;if(!B)return;if(B.ende)endeS(0);else mal()};
const zieh=()=>{if(FELD.laeuft())return;const v=FELD.schnapp(B),t=TEMPO();K.runde(B,bef,()=>R.r(s));if(!t)return nachR();spielt('Vorspulen',()=>FELD.schnell());FELD.runde(v,B,t,nachR)};
/* Hauptleute fuehren: schnell, aber sichtbar */
const lass=()=>{if(FELD.laeuft())return;if(!TEMPO()){K.durch(B,'',()=>R.r(s));return nachR()}let halt=0;const w=()=>{if(halt||!B)return;if(B.ende)return nachR();const v=FELD.schnapp(B);K.runde(B,null,()=>R.r(s));FELD.runde(v,B,B.ende?1.3:2.4,w);spk()};spielt('Sofort zum Ende',()=>{halt=1;FELD.sofort();K.durch(B,'',()=>R.r(s));nachR()});w()};
"""+s[c:]
r("${kn('Hauptleuten überlassen',()=>{K.durch(B,'',()=>R.r(s));endeS(0)})}","${kn('Hauptleuten überlassen',lass)}")
r("<p>Roter Balken: Mut des Feindes. Gelb: Euer Mut. Blau: Müdigkeit.</p>","<p>Oben kämpft links, in der Mitte die Mitte, unten rechts. Gelber Balken: Euer Mut. Roter: Mut des Feindes. Blau: Müdigkeit.</p>")
# Lehrer auf neues Raster
r("l:()=>document.querySelector('.s3'),u:1","l:()=>$('bw'),u:1")
r("return document.querySelectorAll('.s3 .bf')[g===undefined?1:g].children[g===undefined?1:2]","return document.querySelector(`[data-o=${g===undefined?'H1':'L'+g}]`)")
r("Es wird links, in der Mitte und rechts gekämpft. <b>Rot</b> ist der Feind, <b>grün</b> seid Ihr. Der Balken zeigt den Mut. Ist er leer, läuft die Seite davon.","Das ist das Schlachtfeld: oben links, in der Mitte die Mitte, unten rechts. <b>Eure Leute stehen auf der linken Seite.</b> Die Balken zeigen den Mut. Ist er leer, bricht die Reihe.")
r("Seht Ihr „will angreifen“? Dagegen hilft <b>Lauern</b>.","Ganz rechts seht Ihr, was der Feind vorhat. Hier will er <b>angreifen</b>. Dagegen hilft <b>Lauern</b>.")
r("Unter dem Feind steht, was er vorhat. Haltet hier erst einmal.","Ganz rechts seht Ihr, was der Feind vorhat. Haltet hier erst einmal.")
r("{k:'Schlacht',u:1,t:()=>greift()","{k:'Schlacht',t:()=>greift()")
# Meldungen mit Folgen
i=s.index("let tz;const sag=");j=s.index("\n",i);s=s[:i]+"let tz;const sag=t=>{if(!t||LE)return;satzNeu=t;setTimeout(()=>{if(satzNeu==t){satzNeu='';toast(t,'')}},0)};"+s[j:]
r("const m=R.antwort(s,i);if(m)sag(m);","const m=R.antwort(s,i);if(!m&&!LE)siegel();if(m)sag(m);")
r("()=>{R.woche(s);tab='hof';mal(1)}","()=>{R.woche(s);tab='hof';mal(1);wochenwechsel();$('i').classList.add('neu')}")
r("function mal(oben){F.length=0;","function mal(oben){if(FELD.laeuft())return;$('a').classList.remove('spielt');$('i').classList.toggle('blatt',!!(s.frage||!B&&(verl||s.ende)));$('i').classList.toggle('erg',!!(!s.frage&&!B&&(verl||s.ende)));$('i').classList.remove('neu');F.length=0;")
r("sch0=(f,g=40)=>{","sch0=(f,g=40)=>{if(BIL[f])return bil(f,Math.round(g*1.12));")
r("if(R.FU[f].h==w)return sch0(f,g*.86)","if(R.FU[f].h==w)return f=='mari'?pic(...POR.fuerstin,g):sch0(f,g*.9)")
r("${wer0(f.wer,54)}","${s.frage.id=='koenigszug'?pic(...POR.koenig,54):wer0(f.wer,54)}")
r("<span>${D.h}, ${D.n}</span>","<span>${D.h}</span>")
r("Was er von Euch hält","${f=='mari'?'Was sie von Euch hält':'Was er von Euch hält'}")
r("x.k=='kirche'?'kirche':x.k","x.k=='kirche'?'kirche2':x.k")
r("kn('Über die Symbole',auf(()=>`<h2>Symbole</h2><p>Die Symbole sind Platzhalter von game-icons.net (Lorc, Delapouite und andere), Lizenz CC BY 3.0, für Falkenau eingefärbt.</p><p>game-icons.net<br>creativecommons.org/licenses/by/3.0</p>","kn('Über das Spiel',auf(()=>`<h2>Falkenau</h2><p>Bilder und Symbole wurden für dieses Spiel erstellt.</p><p>Schriften: Almendra und Alegreya, frei nach der SIL Open Font License.</p>")
r("/* Platzhalter-Symbole: game-icons.net, CC BY 3.0, eingefaerbt */","")
s=re.sub(r'const IC=\{.*?\};','const IC={};',s,count=1);s=s.replace("mi(IC[i]?i:'eigen'","mi(BIL[i]?i:'eigen'")
r('Heute hättet Ihr ${v.filter(x=>x.ja).length} von 4 nötigen Stimmen','Heute: ${v.filter(x=>x.ja).length} von 4 Stimmen')
r("WI={","WI={Gesandter:'gesandter',")
r("/* ---------- Fenster ---------- */",open('seiten.js').read()+"/* ---------- Fenster ---------- */")
r("$('u').innerHTML=u;i.innerHTML=c;","$('u').innerHTML=u;i.innerHTML=c;punkte();")
r('>${vz(ru(H.e[k]))}</span><small>','>${ru(H.e[k])?vz(ru(H.e[k])):""}</span><small>')
r("kn('−4',","kn('<span class=\"k\">Entlassen</span>4 Mann',")
r("Euer Rat nennt das Wichtigste. Ein Tipp bringt Euch direkt hin.","Euer Rat nennt das Wichtigste. Ein Tipp bringt Euch direkt hin. Unten im Menü zeigt eine <b>Raute</b>, wo etwas wartet. Rot ist dringend.")
r("<b>Diese Woche</b> zeigt, was geschehen ist. Darunter sagt Euer Rat, was am dringendsten ist.","In der Mitte steht, was am <b>dringendsten</b> ist. Tippt darauf. Eine Raute im Menü heißt: Dort wartet etwas. Rot ist dringend.")
r("l:()=>kf('Hingehen')||$('i')","l:()=>document.querySelector('#i .rat')||$('i')")
r("+kn(`${R.JZ[R.jz(s)]}<small>${ic('w'+R.jz(s),17)}Wo. ${s.w%16+1}</small>`,()=>sag(`Jahr ${R.jahr(s)} von 4, Woche ${s.w%16+1} von 16. Ruf ${ru(s.ruf)}.`))","+kn(`${s.leute}${H.frei>0?` <span class=\"b\" style=\"font-weight:400\">${H.frei} frei</span>`:''}<small>${ic('bauer',17)}Bauern</small>`,()=>geh('dorf.arbeit'))")
r("kn('Nächste Woche',()=>{","kn(`Nächste Woche<span class=\"wo\">${R.JZ[R.jz(s)]}, Woche ${s.w%16+1} von 16</span>`,()=>{")
r("um den Grund zu sehen.',l:()=>$('r')}","um den Grund zu sehen. Unten rechts steht, wie viele <b>Bauern</b> Ihr habt und wie viele <b>frei</b> sind.',l:()=>$('r')}")
r("<b>2. Wohin?</b>`","<div><b>2. Wohin?</b>${l.length?'':'<span class=\"k o\">Wählt zuerst oben, wer mitzieht.</span>'}</div>`")
r("kn(mi(t.typ,`${t.n} ${K.TYP[t.typ].n}<span","kn(mi(t.typ,`${t.n} ${TN(t.n,t.typ)}<span")
r("<b style=\"flex:1\">${R.GEB[g].n}</b><b class=\"${fa(l.e)}\">${l.p.length?vz(l.e):''}</b></div>`","<span style=\"flex:1;min-width:0\"><b>${R.GEB[g].n}</b>${innerHeight<640?'':`<span class=\"k ez\">${WOZU[g]}</span>`}</span><b class=\"${fa(l.e)}\">${l.p.length?vz(l.e):''}</b></div>`")
r("${seg('kopf',[['kann','Können'],['fort','Fortschicken'],['reden','Reden']])}","${seg('kopf',[['kann','Können'],['fort','Fortschicken'],['reden','Reden']])}${p.amt&&tb=='kann'?kn(`${R.AMT[p.amt].n}: jemand anderen einsetzen`,auf(()=>amtW(p.amt)),'v'):''}")
r("Neue bekommt Ihr hier.',z:()=>kf('Anwerben')}","Mit den Knöpfen rechts werbt Ihr neue an.',l:()=>$('i')}")
r("schlagen Speere.',l:()=>document.querySelector('#i .zwei')}","schlagen Speere. Das steht hier auch immer dabei.',l:()=>$('i')}")
r("<b>Trupps:</b> Wer viel kämpft und übt, wird besser.","<b>Truppen:</b> Rechts anwerben. Links tippen für Hauptmann und Entlassen. Wer kämpft und übt, wird besser.")
r("Steuern bringen Gold, kosten aber Stimmung. Gutes Essen hebt sie.","Steuern bringen Gold, drücken aber die Laune. Gutes Essen hebt sie.")
r("'<b>Ämter:</b> Setzt den Besten auf jedes Amt.','<b>Köpfe:</b> Schickt Leute auf Reisen","'<b>Eure Leute:</b> Rot heißt, das Amt ist leer. Tippt darauf und setzt jemanden ein.','<b>Jemanden antippen:</b> Schickt Leute auf Reisen")
chw=s[s.index("const chronikW=()=>{"):];chw=chw[:chw.index("\n")]
r(chw,"const chronikW=()=>`<h2>Falkenau</h2><p>Bilder und Symbole wurden für dieses Spiel erstellt.</p><p>Schriften: Almendra und Alegreya, frei nach der SIL Open Font License.</p>${zu()}`;")
r("${kn('Einführung',()=>lehre())}${kn('Übungsschlacht',()=>lehre(LSCH))}</div>","${kn('Einführung',()=>lehre())}${kn('Übungsschlacht',()=>lehre(LSCH))}${kn('Neues Spiel',auf(neuS))}${kn('Über das Spiel',auf(chronikW))}</div>")
r("u=kn('Neues Spiel',()=>{s=R.neu(Date.now()%2147483000);tab='hof';mal(1)},'h v')","u=`<div class=\"q\" style=\"margin:0\">${kn('Chronik lesen',()=>CHR.auf(),'h')}${kn('Neues Spiel',()=>{s=R.neu(Date.now()%2147483000);tab='hof';mal(1)})}</div>`")
r("function lern(){const l=$('l');l.className='';l.innerHTML='';ziel=null;","function lern(){const l=$('l');l.className='';l.innerHTML='';ziel=null;if($('cb'))return;")
r("spk();lern()}","spk();if(B){FELD.los(B);if(!sch&&!satzNeu)$('t').style.display='none'}else if(!s.frage&&!s.ende&&!s.kampf&&!verl&&tab!='hof'&&!document.querySelector('.dorf')){const q=document.createElement('div');q.className='zier fix';q.setAttribute('aria-hidden','true');if($('i').scrollHeight+44<=$('i').clientHeight+1||$('i').lastElementChild.getBoundingClientRect().bottom+50<$('i').getBoundingClientRect().bottom)$('i').append(q)}else if(s.frage||s.ende||verl){const q=document.createElement('div');q.id='hb';q.setAttribute('aria-hidden','true');$('i').append(q)}HOFB.los();$('jw').innerHTML=jahrband();rueck();lern()}")
r("if(b&&!b.disabled)F[b.dataset.f]();","if(b&&!b.disabled){TON('tipp');$('t').style.display='none';F[b.dataset.f]()}")
r("return mal(1)}const r=R.kampfende(","return mal(1)}const r=R.kampfende(")
r("wer0('Kanzler',44)","wer0('Kanzler',42)")
import re
m=re.search(r"function lern\(\)\{",s);assert m;s=s[:m.end()]+"$('a').classList.toggle('leh',!!LE);if(FELD.laeuft()){$('l').className='';return}"+s[m.end():]
import json
k=open('feld.js').read()
for x,y in(('/*TEILE*/',open('teile.json').read()),('/*BEIMASSE*/',open('beiwerk.json').read()),('/*KRIEGER*/',json.dumps({f:W+b64(f'k_{f}.webp') for f in('falke','eber','mari','kauf','schar','raeuber')})),('/*WIESE*/',json.dumps([W+b64('wiese.webp'),W+b64('beiwerk.webp')]))):assert x in k;k=k.replace(x,y)
KN='bogen speer schwert reiter haus markt kirche kaserne holzf feld schmiede bruch grube speicher schenke spital brunnen stall mauer turm bote bischof fuerstin koenig'.split()
r('<div id="a"','<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'+''.join(f'<image id="pi-{n}" width="242" height="370" href="{W+b64(f"c_{n}.webp")}"/>' for n in KN)+''.join(f'<image id="si-{f[2:-5]}" width="128" height="128" href="{W+b64(f)}"/>' for f in sorted(os.listdir('.')) if f.startswith('s_') and f.endswith('.webp'))+'</defs></svg><div id="a"')
r("const ic=(n,g=22",open('bilder.js').read()+"const ic=(n,g=22")
r('gap:3px;width:26px">${ic(best(p),24)}','gap:3px;width:36px">${gesicht(p,34)}')
# Dorf, Fenster, Gesichter
r("${ic(GI[d.g]||d.g,innerHeight<700?24:innerHeight<780?30:38)}${R.GEB[d.g].n}<span","${ic(GI[d.g]||d.g,innerHeight<700?24:innerHeight<780?30:38)}<span class=\"na\">${R.GEB[d.g].n}</span><span")
r("<p>${R.GEB[g].t}</p>","<div class=\"kz\">${innerHeight>640?karte0(GI[g]||g,92):''}<p>${R.GEB[g].t}</p></div>")
r("let n=WI[w];if(!n){const p=s.koepfe.find(p=>w.startsWith(p.n));","const p=s.koepfe.find(p=>w.startsWith(p.n)||p.amt&&p.amt==WI[w]);if(p)return gesicht(p,g);let n=WI[w];if(POR[GSP[n]])return pic(...POR[GSP[n]],g);if(!n){")
r("\nfrag0=!lm.fertig;mal(1)</script>","\n"+open('klang.js').read()+k+open('chronik.js').read()+"\nfrag0=!lm.fertig;mal(1);document.fonts&&document.fonts.ready.then(()=>mal())</script>")
open('ui.html','w').write(s)
