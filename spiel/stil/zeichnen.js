/* Zeichenkasten für Falkenau: flacher Vektorstil aus Code.
   Dicke dunkle Außenlinie, dünne Innenlinien, gedeckte Farben, Licht von links oben.
   Eine Form = Punkte [x,y] gerade, [cx,cy,x,y] gebogen, [a,b,c,d,x,y] doppelt gebogen.
   Läuft im Browser und in Node. */
(function(W){
const I='#2a1b12';
/* Farbe = [Grund, Schatten, Licht] */
const F={stahl:['#8c9194','#646a6e','#b9bec0'],eisen:['#565b5f','#3f4448','#777d81'],gold:['#b58a3c','#8a6428','#d9b769'],
 leinen:['#cdbd98','#a8966f','#e2d6b8'],putz:['#d8c8a2','#b3a178','#e8dcbd'],wolle:['#8b7a5c','#6b5c43','#a5946f'],leder:['#6f492c','#4e311d','#8f6440'],leder2:['#4b3526','#35241a','#66493a'],
 hose:['#5c5140','#433a2d','#776a55'],holz:['#7a5532','#573a20','#9c7547'],balken:['#5d3f27','#432c1a','#7a5636'],haut:['#c99a78','#a37455','#dfb796'],braun:['#5a3a22','#402816','#74502f'],
 rot:['#8a3527','#64241a','#a9503f'],weiss:['#e4dbc6','#bdb196','#f3ecdc'],stein:['#9b9486','#787165','#b8b1a2'],stroh:['#b2914f','#8a6d36','#cdb06f'],ziegel:['#93523a','#6d3827','#ae6c50'],
 gruen:['#6b7447','#4e5633','#87905f'],brot:['#b07a3e','#85572a','#d3a262'],schnee:['#e6e8e6','#c3cacd','#f6f7f5'],dunkel:['#33241a','#241810','#46331f'],blau:['#3f5874','#2c4058','#5b7795'],rauch:['#b9ad95','#9d917a','#cdc3ad']};
const HERR={rot:'#8a3527',gruen:'#55643c',blau:'#3f5874',ocker:'#ad7f36'};
const herr=h=>[h,'#1a0c0640','#ffffff26'];
let nr=0;
const d=(p,z=1)=>p.map((q,i)=>(i?{2:'L',4:'Q',6:'C'}[q.length]:'M')+q.map(v=>+v.toFixed(2)).join(' ')).join('')+(z?'Z':'');
/* gefüllte Form mit Schatten sh, Licht hi und Innenlinie t */
function form(p,c,sh=[],hi=[],t=1.25){const k='z'+(++nr),D=d(p);
 return{a:`<path d="${D}" fill="${c[0]}"/>`+(sh.length+hi.length?`<clipPath id="${k}"><path d="${D}"/></clipPath><g clip-path="url(#${k})">${sh.map(q=>`<path d="${d(q)}" fill="${c[1]}"/>`).join('')}${hi.map(q=>`<path d="${d(q)}" fill="${c[2]}"/>`).join('')}</g>`:'')+(t?`<path d="${D}" fill="none" stroke="${I}" stroke-width="${t}" stroke-linejoin="round"/>`:''),r:D}}
const li=(p,t=.8,c=I,o=1)=>({a:`<path d="${d(p,0)}" fill="none" stroke="${c}" stroke-width="${t}" stroke-linecap="round" stroke-linejoin="round" opacity="${o}"/>`});
const rund=(x,y,a,b=a)=>{const k=.5523;return[[x+a,y],[x+a,y+k*b,x+k*a,y+b,x,y+b],[x-k*a,y+b,x-a,y+k*b,x-a,y],[x-a,y-k*b,x-k*a,y-b,x,y-b],[x+k*a,y-b,x+a,y-k*b,x+a,y]]};
const pk=(x,y,r=.8,c=I)=>({a:`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"/>`});
/* Teile nur innerhalb einer Form zeigen */
function innen(p,L){const k='z'+(++nr);return{a:`<clipPath id="${k}"><path d="${d(p)}"/></clipPath><g clip-path="url(#${k})">${L.map(l=>l.a).join('')}</g>`}}
/* alles verschieben oder drehen */
const lage=(t,L)=>({a:`<g transform="${t}">${L.map(l=>l.a).join('')}</g>`,g:`<g transform="${t}">${rand(L)}</g>`});
const rand=L=>L.map(l=>l.g||(l.r?`<path d="${l.r}"/>`:'')).join('');
/* Gruppe: erst die dicke Außenlinie aller Formen, dann die Formen */
const gruppe=(L,aussen=5)=>`<g fill="${I}" stroke="${I}" stroke-width="${aussen}" stroke-linejoin="round">${rand(L)}</g>${L.map(l=>l.a).join('')}`;
const bild=(L,b,aussen=5,extra='')=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="${b.join(' ')}" width="${b[2]}" height="${b[3]}">${extra}${gruppe(L,aussen)}</svg>`;
/* gleichbleibender Zufall, damit jedes Bild immer gleich aussieht */
const wuerfel=s=>()=>(s=s*16807%2147483647)/2147483647;
W.Z={I,F,HERR,herr,d,form,li,rund,pk,innen,lage,gruppe,bild,wuerfel};
})(typeof window=='undefined'?globalThis:window);
