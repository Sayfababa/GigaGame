/* Setzt Figuren aus den Einzelteilen der Rüstkammer zusammen und schreibt sie als feste Bilder nach spiel/stil/figuren.json.
   Neue Teile (Paladin, Dorfbewohner) werden hier mit demselben Zeichenkasten gezeichnet. */
const fs=require('fs'),P=require('path'),{chromium}=require('playwright'),R=P.join(__dirname,'../..');
for(const f of['zeichnen','gebaeude','waren','zierrat'])require(R+'/spiel/stil/'+f+'.js');
const{I,F,form,li,rund,pk,gruppe}=Z;
const HA=F.haut,W_=F.weiss,RO=F.rot,HR=['#6b4a2b','#4a3019','#8d6740'];
const gesicht=(bart,haar)=>[form([[-7,-9],[5,-6],[7,3],[-8,3]],HA,[[[-8,-9],[8,-9],[8,-2],[-8,0]]]),form([[-9,-32],[-2,-39,9,-38],[14.5,-35,14,-26],[16,-20.5,13.6,-18.6],[13.4,-9.5,8,-5],[1,-3.4,-5,-8],[-10,-16,-9,-32]],HA,[[[-10,-40],[-2,-40],[-2,-16],[2,-3],[-10,-3]]],[[[6,-20],[9,-20],[8,-17]]]),
 ...(bart?[form([[-4,-19],[0,-14],[5,-14.6],[9,-15],[13.4,-14.4],[13,-7],[8,-2],[1,-2.4],[-4,-8]],bart,[[[-4,-19],[1,-14],[2,-2],[-5,-4]]],[],.9)]:[]),
 li([[2.6,-25.2],[5,-26.2],[7.4,-25]],1),li([[10.4,-25.2],[12,-26],[13.6,-25]],1),pk(5.4,-22.6,1),pk(11.7,-22.6,1),li([[9.6,-22],[11.4,-17.6],[9,-17]],.7),li([[5.8,-11.6],[8,-11.2],[10.4,-11.8]],.9),
 ...(haar?[form([[-9,-4],[-14,-14,-12,-32],[-8,-44,4,-43],[15,-42,14.6,-31],[6,-35,1,-30],[-3,-24,-2,-14],[-3,-6,-9,-4]],haar,[[[-15,-40],[-7,-38],[-6,-4],[-15,-4]]],[[[0,-41],[6,-42],[8,-38],[2,-37]]])]:[])];
const rock=h=>[[-19,-13],[19,-13],[24,h*.3],[28,h-4],[18,h+1,9,h+1],[5,h*.35],[0,h+2],[-14,h+4,-26,h-1],[-23,h*.3]];
const BR=[[-13,-74],[0,-70,14,-74],[24,-70],[26,-50,20,-32],[18,-13],[-20,-13],[-23,-36],[-28,-56,-27,-68]];
const SB=[[[11,-76],[28,-76],[28,-10],[9,-10],[15,-40]],[[-30,-72],[-23,-68],[-19,-36],[-17,-12],[-26,-12]]];
const gurt=(c,s)=>[form([[-21,-17],[0,-13.6,20,-17],[20,-11],[0,-7.6,-21,-11]],c,[[[-21,-13],[0,-9.6],[20,-13],[20,-6],[-21,-6]]]),form([[2.4,-16.4],[8.6,-16.4],[8.6,-8.4],[2.4,-8.4]],s,[],[],.8)];
/* Rotes Kreuz mit breiten Enden */
const kreuz=(x,y,a,b)=>form([[x-b*.55,y-b*.55],[x-b*.9,y-a],[x+b*.9,y-a],[x+b*.55,y-b*.55],[x+a*.82,y-b*.9],[x+a*.82,y+b*.9],[x+b*.55,y+b*.55],[x+b*.9,y+a*1.3],[x-b*.9,y+a*1.3],[x-b*.55,y+b*.55],[x-a*.82,y+b*.9],[x-a*.82,y-b*.9]],RO,[],[],.9);
const NEU={
 kopfP:[...gesicht(HR,HR),form([[-15,-3],[0,4,13,-3],[18,5],[2,12,-19,5]],F.eisen,[[[5,-5],[19,-5],[19,12],[5,12]]]),...[-10,-5,0,5,10].map(x=>li([[x-2,2],[x,5],[x+2,2]],.8,F.stahl[2]))],
 rumpfP:[form(rock(30),W_,[[[-20,-13],[20,-13],[21,-7],[-21,-7]],[[18,-13],[34,30],[20,36],[14,4]],[[-32,30],[-24,2],[-18,-10],[-17,36]]]),...[[-11,-14],[-3,-6],[12,17]].map(([a,b])=>li([[a,-4],[b,27]],.8,I,.4)),li([[-25,24],[-13,28,0,27]],1.6,F.gold[0]),li([[8,27],[18,26,27,23]],1.6,F.gold[0]),form(BR,W_,SB),kreuz(1,-49,14,5.4),...gurt(F.leder,F.gold)],
 schildP:[form([[-19,-34],[0,-38,19,-34],[21,4,0,38],[-21,4,-19,-34]],F.gold,[[[8,-40],[24,-40],[24,40],[0,40]]]),form([[-15.4,-30.6],[0,-34,15.4,-30.6],[17,3,0,32],[-17,3,-15.4,-30.6]],W_,[[[7,-40],[24,-40],[24,40],[0,40]]],[],1),form([[-3.4,-33],[3.4,-33],[3.4,-14],[16.4,-14],[15.6,-7.4],[3.4,-7.4],[2.4,26],[0,30],[-2.4,26],[-3.4,-7.4],[-15.6,-7.4],[-16.4,-14],[-3.4,-14]],RO,[],[],.9)],
 axt:[form([[-30,-2.6],[60,-3],[62,0],[60,3],[-30,2.6]],F.holz,[[[-30,.6],[62,.6],[62,4],[-30,4]]]),form([[42,-4],[58,-4],[59,8],[66,20],[52,25,37,20],[43,8]],F.stahl,[[[37,18],[66,18],[66,26],[37,26]]],[[[45,-2],[48,-2],[47,10],[44,14]]]),form([[42,-7],[58,-7],[58,-3],[42,-3]],F.eisen,[],[],1)],
};
const KASTEN={kopfP:[-30,-58,60,76],rumpfP:[-40,-84,82,124],schildP:[-26,-44,54,90],axt:[-36,-14,108,46]};
const T=R+'/bilder/puppen/flach/',B=JSON.parse(fs.readFileSync(T+'b.json'));
(async()=>{const b=await chromium.launch(),p=await b.newPage();await p.route(/^https?:/,r=>r.abort());const ohne=fs.readFileSync(R+'/proben/ruestkammer.html','utf8').replace('<script>{\n','<script>\n').replace(/\}<\/script><\/body>/,'</script></body>');await p.setContent(ohne);await p.waitForFunction('window.__ok');
 const LOG=await p.evaluate(KASTEN=>{window.requestAnimationFrame=()=>0;const aus={};
  for(const n in KASTEN){D.teil[n]={b:KASTEN[n],p:[0,0],q:null,f:0};const c2=document.createElement('canvas');c2.width=c2.height=9;for(const s of['','_rand','_fern'])IM[n+s]=c2}
  const NAME=new Map;for(const k in IM)NAME.set(IM[k],k);
  const mach=(K,ersatz,dreh)=>{const log=[];for(const n in ersatz)[D.teil[n],ersatz[n].alt]=[{...D.teil[ersatz[n].neu],f:D.teil[n].f},D.teil[n]];
   const alt=c.drawImage,um={};for(const n in ersatz)um[n]=ersatz[n].neu;c.setTransform(1,0,0,1,0,0);
   c.drawImage=function(i,...a){const m=c.getTransform();let k=NAME.get(i);if(a.length>4&&a[1]>0)return;const e=k.replace(/_(rand|fern|rot|blau|gruen|ocker)/g,'');log.push([um[e]||e,/_rand/.test(k)?1:0,/_fern/.test(k)?1:0,[m.a,m.b,m.c,m.d,m.e,m.f].map(v=>+v.toFixed(4)),NAME.size])};
   const h={...halt(stehen(0),K.waffe),...dreh};figur(h,'rot',1,0,0,1,{u:9,flug:0},K);c.drawImage=alt;for(const n in ersatz)D.teil[n]=ersatz[n].alt;return log};
  aus.paladin=mach(tr('P',5,5,5,5,3,1,0,0),{kopf6:{neu:'kopfP'},rumpf6:{neu:'rumpfP'},schild4:{neu:'schildP'}},{});
  aus.dorf=mach(tr('D',1,1,1,2,4,0,0,0),{schwert:{neu:'axt'}},{o:12,u:-118,s:-172,d:34});
  aus.soldat=mach({...TRUPPE[1][1]},{},{});
  return aus},KASTEN);
 let u=0;const teil=(n,r,farbe,fern)=>{if(NEU[n]){const g=gruppe(NEU[n],0);return r?`<g fill="${I}" stroke="${I}" stroke-width="6.2" stroke-linejoin="round">${NEU[n].map(l=>l.r?`<path d="${l.r}"/>`:'').join('')}</g>`:NEU[n].map(l=>l.a).join('')}
  let s=fs.readFileSync(T+n+(r?'_rand':'')+'.svg','utf8').replace(/<svg[^>]*>|<\/svg>|<defs>.*?<\/defs>/gs,'').replaceAll('F1',farbe);const k='f'+(++u)+'_';return`<g transform="scale(${1/6})">`+s.replace(/id="([^"]+)"/g,`id="${k}$1"`).replace(/url\(#(?!mail|schuppe)([^)]+)\)/g,`url(#${k}$1)`)+'</g>'};
 const knapp=s=>s.replace(/(id="|url\(#)z(\d)/g,'$1p$2').replace(/(\d+\.\d)0(?=[ LQCZ"])/g,'$1').replace(/(\d)\.0(?=[ LQCZ"])/g,'$1');
 const DEF=fs.readFileSync(T+'kopf5.svg','utf8').match(/<defs>.*?<\/defs>/s)[0],O={};
 const setz=(n,b,farbe,vor='')=>{O[n]=knapp(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="${b.join(' ')}" width="${b[2]}" height="${b[3]}">${DEF}<ellipse cx="0" cy="-5" rx="46" ry="9" fill="#5c4024" opacity=".3"/>${vor}${LOG[n].map(([t,r,f,m])=>`<g transform="matrix(${m.join(' ')})">${teil(t,r,farbe,f)}</g>`+(f&&!r?'':'')).join('')}</svg>`)};
 const km=LOG.paladin.find(l=>l[0]=='kopfP')[3];
 setz('paladin',[-74,-214,150,222],F.weiss[0],`<g transform="matrix(${km.join(' ')})">${gruppe(ZIER.kranz(2,-23,24,34,24),4)}</g>`);
 setz('dorf',[-88,-214,150,222],'#77704a');setz('soldat',[-84,-262,162,270],'HERRFARBE');
 fs.writeFileSync(R+'/spiel/stil/figuren.json',JSON.stringify(O));for(const n in O)console.log(n,O[n].length>>10,'KB');
 await b.close()})();
