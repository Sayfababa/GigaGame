/* Gebäude: vorn der Giebel, rechts läuft die Seite nach hinten weg. o.schnee = Winter, o.farbe = Farbe des Herrschers */
(function(W){
const{I,F,HERR,herr,form,li,rund,pk,innen,wuerfel,bild}=W.Z;
const mix=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t];
/* Viereck a b c d, Punkt bei u (a nach b) und v (a nach d) */
const feld=(a,b,c,d)=>(u,v)=>mix(mix(a,b,u),mix(d,c,u),v);
const viereck=(q,u,v,b,h)=>[q(u,v),q(u+b,v),q(u+b,v+h),q(u,v+h)];
function mauer(q,P,reihen,je,s){const r=wuerfel(s),L=[];for(let y=0;y<reihen;y++)for(let x=0;x<je;x++){const u=(x+(y%2)*.5)/je,f=r();if(f<.45){const v=y/reihen,b=.72/je,h=.68/reihen;L.push(form(viereck(q,u,v+.12/reihen,b,h),f<.22?F.stein:F.stein,[],[],0));L[L.length-1].a=L[L.length-1].a.replace(F.stein[0],f<.22?F.stein[1]:F.stein[2]);if(f<.3)L.push(li([...viereck(q,u,v+.12/reihen,b,h),q(u,v+.12/reihen)],.5,I,.45))}}return innen(P,L)}
/* Dachfläche: a First vorn, b First hinten, c Traufe hinten, d Traufe vorn */
function dach(a,b,c,d,art,schnee,s=3){const q=feld(a,b,c,d),r=wuerfel(s),L=[],col=F[art],n=art=='stroh'?9:6;
 let P;if(art=='stroh'){P=[a,b,c];for(let i=n;i>=0;i--){const u=i/n;P.push(q(u,1+(i%2?.045:-.02)+r()*.03))}}else P=[a,b,c,d];
 L.push(form(P,col,[[q(0,.72),q(1,.72),q(1,1.2),q(0,1.2)],[q(.9,0),q(1.05,0),q(1.05,1.1),q(.94,1.1)]],[[q(0,.04),q(.8,.04),q(.7,.13),q(0,.13)]],1.4));
 const M=[];if(art=='stroh'){for(let i=0;i<34;i++){const u=r(),v=r()*.85,l=.1+r()*.13;M.push(li([q(u,v),q(u+.004,v+l)],.8,col[1],.95))}for(const v of[.34,.67])M.push(li([q(0,v),q(.5,v+.02),q(1,v)],1,I,.5))}
 else for(let y=1;y<=n;y++){const v=y/n;M.push(li([q(0,v),q(1,v)],.8,I,.6));for(let x=0;x<11;x++){const u=(x+(y%2)*.5)/11;M.push(li([q(u,v-1/n),q(u,v)],.6,I,.45))}}
 L.push(innen(P,M));
 if(schnee){const S=[a,b,q(1,.62)];for(let i=6;i>=0;i--){const u=i/6;S.push([...q(u+.08,.8+r()*.1),...q(u,.5+r()*.2)])}L.push(form(S,F.schnee,[[q(0,.5),q(1,.5),q(1,1),q(0,1)]],[],1.1))}
 return L}
const strich=(a,b,t,c=F.balken)=>{const l=Math.hypot(b[0]-a[0],b[1]-a[1]),n=[-(b[1]-a[1])/l*t/2,(b[0]-a[0])/l*t/2];return form([[a[0]+n[0],a[1]+n[1]],[b[0]+n[0],b[1]+n[1]],[b[0]-n[0],b[1]-n[1]],[a[0]-n[0],a[1]-n[1]]],c,[],[],.8)};
const tuer=(x,y,b,h)=>[form([[x,y],[x,y-h*.75],[x+b*.08,y-h,x+b/2,y-h],[x+b*.92,y-h,x+b,y-h*.75],[x+b,y]],F.holz,[[[x+b*.7,y-h],[x+b,y-h],[x+b,y],[x+b*.7,y]]],[],1.2),li([[x+b*.34,y-1],[x+b*.34,y-h+1.5]],.7,I,.6),li([[x+b*.67,y-1],[x+b*.67,y-h+1.5]],.7,I,.6),li([[x+1,y-h*.28],[x+b*.75,y-h*.28]],1.3,F.eisen[1]),li([[x+1,y-h*.66],[x+b*.75,y-h*.66]],1.3,F.eisen[1]),pk(x+b*.84,y-h*.45,1.1,F.gold[2])];
const fenster=(x,y,b,h)=>[form([[x,y],[x+b,y],[x+b,y+h],[x,y+h]],F.dunkel,[],[[[x,y],[x+b*.45,y],[x,y+h*.6]]],1.2),li([[x+b/2,y],[x+b/2,y+h]],1,F.balken[2]),li([[x,y+h/2],[x+b,y+h/2]],1,F.balken[2]),form([[x-1.5,y+h],[x+b+1.5,y+h],[x+b+1.5,y+h+2.4],[x-1.5,y+h+2.4]],F.balken,[],[],.8)];
const qualm=(x,y)=>[form([[x,y],[x-7,y-5,x-1,y-10],[x-9,y-15,x,y-21],[x+3,y-28,x+12,y-26],[x+20,y-25,x+17,y-18],[x+18,y-12,x+9,y-13],[x+11,y-7,x+5,y-6],[x+5,y-1,x,y]],F.rauch,[[[x+8,y-30],[x+22,y-30],[x+22,y-12],[x+10,y-12],[x+3,y]]],[],1)];
const gras=(x,y)=>li([[x-3,y-4],[x-1,y],[x,y-6],[x+1,y],[x+4,y-4]],1,F.gruen[1]);
const scheite=(x,y)=>[[0,0],[8,0],[16,0],[4,-6.8],[12,-6.8],[8,-13.6]].flatMap(([a,b])=>[form(rund(x+a,y+b-4,4),F.leinen,[rund(x+a+1.5,y+b-2.6,2.6)],[],1.5),li(rund(x+a,y+b-4,1.6),.6,I,.6)]);
const boden=(x,y,a,b,s)=>`<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${s?'#aab0ad':'#5c4024'}" opacity="${s?.55:.28}"/>`;

function wohnhaus(o={}){const s=o.schnee,h=[84,-30],A=[0,0],B=[74,0],C=[74,-44],P=[37,-96],D=[0,-44],p=q=>[q[0]+h[0],q[1]+h[1]],q=feld(C,p(C),p(B),B),L=[];
 /* Schornstein und Rauch */
 L.push(...qualm(103,-140),form([[96,-104],[96,-138],[110,-138],[110,-108]],F.stein,[[[104,-140],[112,-140],[112,-100],[104,-100]]],[],1.3),li([[96,-128],[104,-128]],.7,I,.5),li([[99,-119],[110,-119]],.7,I,.5),form([[94,-142],[112,-142],[112,-137],[94,-137]],s?F.schnee:F.stein,[],[],1.2));
 /* Seite */
 const SW=[C,p(C),p(B),B];L.push(form(SW,[F.putz[1],'#97865f',F.putz[0]],[[q(0,0),q(1,0),q(1,.3),q(0,.3)]],[],1.4));
 for(const u of[.04,.36,.68,.97])L.push(strich(q(u,0),q(u,1),5));L.push(strich(q(0,.5),q(1,.5),4.4),strich(q(.38,.5),q(.66,1),3.8));
 const fu=[q(.43,.12),q(.61,.12),q(.61,.44),q(.43,.44)];L.push(form(fu,F.dunkel,[],[],1.2),li([mix(fu[0],fu[1],.5),mix(fu[3],fu[2],.5)],1,F.balken[2]));
 L.push(form([q(0,.88),q(1,.88),q(1,1.04),q(0,1.04)],F.stein,[[q(0,.96),q(1,.96),q(1,1.1),q(0,1.1)]],[],1.2),...[.15,.3,.47,.62,.8].map(u=>li([q(u,.88),q(u,1.04)],.8,I,.7)));
 /* Giebelwand */
 L.push(form([A,D,P,C,B],F.putz,[[[58,-80],[76,-50],[76,0],[60,0]]],[[[4,-40],[22,-60],[24,-40],[8,-8]]],1.4));
 for(const[a,b,t]of[[[3,0],[3,-46],6],[[71,0],[71,-46],6],[[0,-44],[74,-44],6],[[37,-46],[37,-88],4.6],[[14,-46],[37,-70],4],[[60,-46],[37,-70],4],[[42,-2],[42,-42],4.6],[[6,-6],[18,-40],3.8]])L.push(strich(a,b,t));
 L.push(form([[-2,-7],[76,-7],[76,2],[-2,2]],F.stein,[[[-2,-2],[76,-2],[76,3],[-2,3]]],[],1.2),...[8,19,46,57,68].map(x=>li([[x,-7],[x,2]],.8,I,.7)),...tuer(19,2,20,38),...fenster(49,-36,15,16));
 L.push(...fenster(43,-64,9,9));
 /* Dach und Giebelbrett */
 const v=[-5,2],T=[80,-37],F0=[37,-103];L.push(...dach(F0,[F0[0]+h[0]+6,F0[1]+h[1]-2],[T[0]+h[0]+6,T[1]+h[1]-2],T,'stroh',s));
 L.push(form([[-8,-37],[37,-105],[81,-37],[73,-35],[37,-92],[-1,-35]],F.stroh,[[[37,-92],[81,-37],[73,-34],[37,-88]]],[],1.4),...[[-1,-44],[9,-60],[20,-76],[48,-82],[60,-64],[71,-47]].map(([x,y])=>li([[x,y],[x+(x<37?4:-4),y+5]],.8,F.stroh[1])));
 if(s)L.push(form([[-9,-37],[36,-108],[46,-104],[60,-78],[50,-82],[37,-97],[18,-68],[12,-64],[4,-50]],F.schnee,[],[],1.1));
 L.push(...scheite(86,10),gras(-10,6),gras(130,2),gras(170,-20));
 return bild(L,[-22,-178,216,200],5.4,boden(78,-4,98,17,s))}

function muehle(o={}){const s=o.schnee,L=[],h=[34,-12],p=q=>[q[0]+h[0],q[1]+h[1]];
 /* Bock */
 L.push(strich([42,0],[76,-42],7),strich([92,-6],[62,-42],7,F.holz),strich([64,2],[64,-44],10,F.holz),strich([28,2],[104,-4],7),strich([36,-3],[62,-28],5));
 /* Leiter hinten rechts */
 L.push(strich([98,-50],[136,4],4),strich([106,-54],[144,0],4),...[0,1,2,3,4,5].map(i=>strich([102+i*6.3,-46+i*9],[111+i*6.3,-49+i*9],2.6,F.holz)));
 const A=[26,-42],B=[78,-42],C=[78,-112],P=[52,-142],D=[26,-112],q=feld(C,p(C),p(B),B);
 L.push(form([C,p(C),p(B),B],[F.holz[1],'#432c1a',F.holz[0]],[],[],1.4),...[.25,.5,.75].map(u=>li([q(u,0),q(u,1)],.8,I,.6)));const f=[q(.3,.3),q(.72,.3),q(.72,.52),q(.3,.52)];L.push(form(f,F.dunkel,[],[],1));
 L.push(form([A,D,P,C,B],F.holz,[[[66,-142],[80,-112],[80,-40],[66,-40]]],[[[28,-108],[34,-114],[34,-44],[28,-44]]],1.4),...[35,44,61,70].map(x=>li([[x,-43],[x,x<52?-112-(x-26)*1.1:-112-(78-x)*1.1]],.8,I,.55)),strich([26,-46],[78,-46],5),strich([26,-108],[78,-108],4.4));
 const T=[84,-106],F0=[52,-149];L.push(...dach(F0,[92,-162],[124,-119],T,'ziegel',s,9),form([[20,-106],[52,-151],[85,-106],[78,-104],[52,-139],[27,-104]],F.balken,[],[],1.3));
 if(s)L.push(form([[19,-106],[51,-154],[60,-149],[66,-138],[52,-145],[36,-122],[30,-118]],F.schnee,[],[],1.1));
 /* Flügel, etwas schräg gestellt */
 const c=[52,-98];for(let i=0;i<4;i++){const w=(i*90+18)*Math.PI/180,k=Math.cos(w),n=Math.sin(w),m=(x,y)=>[c[0]+x*k-y*n,c[1]+x*n+y*k];
  L.push(form([m(20,2),m(78,2),m(76,21),m(20,19)],F.leinen,[[m(50,0),m(80,0),m(80,24),m(56,24)]],[],1.1),...[32,44,56,67].map(x=>li([m(x,2),m(x,20)],1,F.balken[0])),li([m(20,11),m(77,12)],1,F.balken[0]),strich(m(0,0),m(82,0),5.4))}
 L.push(form(rund(52,-98,6),F.eisen,[],[rund(50.5,-99.5,2)],1.4),gras(22,8),gras(120,10));
 /* Mehlsäcke */
 for(const[x,y]of[[2,8],[15,10]])L.push(form([[x-7,y],[x-9,y-12,x-3,y-17],[x-5,y-21],[x+4,y-21],[x+3,y-17],[x+9,y-12,x+7,y]],F.leinen,[[[x+2,y-22],[x+10,y-22],[x+10,y],[x+3,y]]],[],1.2),li([[x-3,y-17],[x+3,y-17]],1.4,F.leder[0]));
 return bild(L,[-36,-190,196,212],5.4,boden(66,2,78,14,s))}

function kaserne(o={}){const s=o.schnee,H=herr(o.farbe||HERR.rot),L=[],zinnen=(x,y,b,n,c=F.stein)=>{const w=b/(n*2-1);return Array.from({length:n},(_,i)=>form([[x+i*2*w,y],[x+(i*2+1)*w,y],[x+(i*2+1)*w,y-9],[x+i*2*w,y-9]],c,[],[],1.2))};
 /* Halle */
 const h=[92,-32],A=[66,4],B=[146,4],C=[146,-50],P=[106,-104],D=[66,-50],p=q=>[q[0]+h[0],q[1]+h[1]],q=feld(C,p(C),p(B),B),SW=[C,p(C),p(B),B];
 L.push(form(SW,[F.stein[1],'#5f594f',F.stein[0]],[[q(0,0),q(1,0),q(1,.2),q(0,.2)]],[],1.4),innen(SW,[...Array(5)].map((_,i)=>li([q(0,(i+1)/6),q(1,(i+1)/6)],.7,I,.45))),innen(SW,[...Array(18)].map((_,i)=>li([q((i%6+(i/6%2|0)*.5)/6+.05,(i/6|0)/3),q((i%6+(i/6%2|0)*.5)/6+.05,(i/6|0)/3+1/6)],.7,I,.45))));
 for(const u of[.2,.5,.8])L.push(form([q(u-.035,.28),q(u+.035,.28),q(u+.035,.66),q(u-.035,.66)],F.dunkel,[],[],1.2));
 const fr=[A,D,P,C,B],qf=feld([66,-50],[146,-50],[146,4],[66,4]);L.push(form(fr,F.stein,[[[126,-80],[148,-50],[148,5],[130,5]]],[],1.4),mauer(qf,[A,D,C,B],6,7,5));
 L.push(form([D,P,C],F.putz,[[[120,-90],[146,-50],[126,-50]]],[],1.3),strich([66,-50],[146,-50],6),strich([106,-52],[106,-96],5),strich([82,-51],[106,-78],4.4),strich([130,-51],[106,-78],4.4));
 L.push(form([[88,4],[88,-24],[89,-40,106,-41],[123,-40,124,-24],[124,4]],F.stein,[],[],1.3),...tuer(92,4,28,41),li([[106,3],[106,-36]],1.2));
 const T=[153,-42],F0=[106,-112];L.push(...dach(F0,[F0[0]+h[0]+6,F0[1]+h[1]-2],[T[0]+h[0]+6,T[1]+h[1]-2],T,'ziegel',s,7),form([[59,-42],[106,-114],[154,-42],[146,-40],[106,-101],[66,-40]],F.balken,[[[106,-101],[154,-42],[146,-38],[106,-96]]],[],1.4));
 if(s)L.push(form([[70,-60],[105,-117],[116,-112],[130,-86],[118,-94],[106,-106],[90,-80],[80,-72]],F.schnee,[],[],1.1));
 /* Turm */
 const TS=[[62,6],[78,0],[78,-128],[62,-124]],tv=[[14,6],[62,6],[62,-124],[14,-124]];
 L.push(form(TS,[F.stein[1],'#5f594f',F.stein[0]],[],[],1.4),form(tv,F.stein,[[[48,-124],[63,-124],[63,7],[51,7]]],[],1.4),mauer(feld([14,-124],[62,-124],[62,6],[14,6]),tv,13,5,11));
 L.push(form([[33,-20],[33,-36],[38,-42],[43,-36],[43,-20]],F.dunkel,[],[],1.3),form([[31,-62],[31,-76],[38,-83],[45,-76],[45,-62]],F.dunkel,[],[],1.3));
 L.push(form([[64,-124],[84,-130],[84,-142],[64,-136]],[F.stein[1],F.stein[1],F.stein[0]],[],[],1.3),form([[71,-139],[78,-141],[78,-150],[71,-148]],[F.stein[1],F.stein[1],F.stein[0]],[],[],1.2),form([[8,-122],[66,-122],[66,-136],[8,-136]],F.stein,[[[52,-137],[67,-137],[67,-121],[52,-121]],[[8,-126],[66,-126],[66,-121],[8,-121]]],[],1.4),...zinnen(8,-136,58,4));
 if(s)L.push(...[0,1,2,3].map(i=>{const w=58/7,x=8+i*2*w;return form([[x-1,-143],[x+w/2,-151,x+w+1,-143]],F.schnee,[],[],1)}));
 /* Fahne in der Farbe des Herrschers */
 L.push(strich([37,-137],[37,-184],3.4),form([[39,-182],[52,-188,64,-181],[74,-177,84,-181],[76,-170],[84,-160],[72,-157,62,-161],[52,-166,39,-160]],H,[[[60,-190],[70,-190],[66,-150],[56,-150]],[[39,-166],[84,-164],[84,-150],[39,-150]]],[],1.3),form(rund(37,-187,3),F.gold,[],[],1.1));
 L.push(form([[24,-94],[52,-94],[52,-90],[24,-90]],F.balken,[],[],1),form([[26,-90],[50,-90],[50,-54],[38,-62],[26,-54]],H,[[[41,-90],[51,-90],[51,-50],[41,-58]]],[],1.3));
 /* Übungspuppe und Speere */
 L.push(strich([172,28],[172,-16],5),strich([155,-4],[190,-4],5),form([[163,-10],[181,-10],[179,14],[165,14]],F.stroh,[[[174,-11],[182,-11],[180,15],[174,15]]],[],1.3),li([[164,-2],[180,-2]],1.4,F.leder[0]),li([[165,7],[179,7]],1.4,F.leder[0]),form(rund(172,-18,7,8),F.leinen,[rund(176,-16,4,7)],[],1.3));
 L.push(...[204,214,224].flatMap(x=>[strich([x,20],[x+4,-34],2.8),form([[x+4,-48],[x+7.5,-37],[x+4,-32],[x+.5,-37]],F.stahl,[[[x+4,-49],[x+9,-37],[x+4,-31]]],[],1)]),strich([198,20],[236,8],5),strich([200,2],[236,-9],4),gras(4,12),gras(140,16),gras(190,30));
 return bild(L,[-8,-202,262,240],5.4,boden(126,2,128,24,s))}
W.GEB={wohnhaus,muehle,kaserne};
})(typeof window=='undefined'?globalThis:window);
