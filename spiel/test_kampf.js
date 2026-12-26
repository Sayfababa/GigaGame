require('./kampf.js');const N=600;let z=7;const rnd=()=>(z=z*16807%2147483647)/2147483647;
const h=(o,f=1)=>Object.entries(o).flatMap(([typ,n])=>{n=Math.round(n*f);const a=[];while(n>0){a.push({typ,n:Math.min(n,12)});n-=12}return a});
const mix={speer:36,schwert:12,bogen:24,reiter:12},T=K.TAKTIK,tn=Object.keys(T);
const q=(A,B,o={},wie='')=>{let s=0,r=0;for(let i=0;i<N;i++){const k=K.durch(K.neu({tr:h(A,o.fa),taktik:o.ta||T[tn[i%5]]},{tr:h(B,o.fb),taktik:o.tb||T[tn[(i/5|0)%5]],art:'x'},{rnd,land:o.land,vert:o.vert,mauer:o.mauer,geraet:o.geraet}),wie,rnd);s+=k.ende=='sieg';r+=k.runde}return(s/N*100).toFixed(0)+'% ('+(r/N).toFixed(1)+' R)'};
console.log('gleich',q(mix,mix),'| klug gleich',q(mix,mix,{},'klug'),'| klug vs 1.2',q(mix,mix,{fb:1.2},'klug'),'| ohne vs 1.2',q(mix,mix,{fb:1.2}),'| klug vs 1.5',q(mix,mix,{fb:1.5},'klug'),'| klug vs 2',q(mix,mix,{fb:2},'klug'),'| ohne vs 2',q(mix,mix,{fb:2}));
console.log('Konter kostengleich: Speer>Reiter',q({speer:72},{reiter:30}),'Schwert>Speer',q({schwert:36},{speer:63}),'Reiter>Bogen',q({reiter:30},{bogen:60}),'Bogen+Speer>Schwert',q({bogen:36,speer:24},{schwert:38}));
console.log('Mauer 0..3',[0,1,2,3].map(m=>q(mix,mix,{fb:1.5,vert:0,mauer:m,land:m?'mauer':'offen'})).join(' '),'Brücke vs1.5',q(mix,mix,{fb:1.5,land:'bruecke'},'klug'));
console.log('Taktik gegen Taktik (Zeile gewinnt):');for(const a of tn)console.log(a.padEnd(11),tn.map(b=>q(mix,mix,{ta:T[a],tb:T[b]}).slice(0,3).padStart(5)).join(''));
