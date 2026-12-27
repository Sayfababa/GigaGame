/* Baut proben/stilblatt.html: alles in einer Datei, läuft ohne Internet */
const fs=require('fs'),R=require('path').join(__dirname,'../..')+'/',l=f=>fs.readFileSync(R+f,'utf8');
const schrift=[500,800].map(g=>`@font-face{font-family:Alegreya;font-weight:${g};src:url(data:font/woff2;base64,${fs.readFileSync(R+`spiel/schrift/alegreya-latin-${g}-normal.woff2`).toString('base64')}) format("woff2")}`).join('\n');
const s=l('werkzeug/stilblatt/seite.html').replace('/*SCHRIFT*/',()=>schrift).replace('/*KASTEN*/',()=>['zeichnen','gebaeude','waren','zierrat'].map(f=>l(`spiel/stil/${f}.js`)).join('\n')).replace('/*FIGUREN*/',()=>l('spiel/stil/figuren.json').replace(/<\//g,'<\\/'));
fs.writeFileSync(R+'proben/stilblatt.html',s);console.log(s.length>>10,'KB');
