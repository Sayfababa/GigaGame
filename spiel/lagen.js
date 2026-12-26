/* Sind die vier Startlagen aehnlich schwer? */
const{spiel}=require('./bot.js');const c={};for(let i=0;i<150;i++){const s=spiel('klug',9000+i*17+(+process.argv[2]||0));const k=R.LAGE[s.lage].n;(c[k]=c[k]||[]).push(s.ende)}for(const k in c)console.log(k,c[k].length,'Stimmen',(c[k].reduce((a,b)=>a+b.j,0)/c[k].length).toFixed(2),'König',c[k].filter(x=>x.koenig).length)
