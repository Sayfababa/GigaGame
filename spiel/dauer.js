/* Bruchtest: viele zufaellige Partien, wirft bei kaputtem Zustand */
const{spiel}=require('./bot.js');let n=+process.argv[3]||0,n0=n;const t=Date.now(),z=+process.argv[2];while(Date.now()-t<45000){spiel(['zufall','faul','klug'][n%3],z*100000+n);n++}console.log('Partien ohne Fehler',n-n0)
