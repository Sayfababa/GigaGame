import json,re
P='../flacher_stil/'
q=open(P+'pferd.html').read()
e=q[q.index("const G={huefte"):q.index("/* Boden mit Gras, läuft")]
def r(a,b,n=1):
    global e
    assert e.count(a)==n,(e.count(a),a);e=e.replace(a,b)
r("let klasse=5,kleid={...TRUPPE[5][2]},feind={...TRUPPE[5][1]};","")
i=e.index("const zufall=()=>");j=e.index("\n",i);e=e[:i]+e[j:]
r("let RAND=0,farbe='rot',modus='stehen',t0=0,T=0,langsam=false,gel=false,W=0,H=0,dpr=1,staub=[],spur=[];","let RAND=0,gel=false;")
r("i=IM[!RAND&&o.fern?e+'_fern':e]","i=IMG[!RAND&&o.fern?e+'_fern':e]")
r("const FLUG","const FLUG",0)
e=e.replace("X+f*FLUG","X+f*620")
aw=q[q.index("function abwurf"):q.index("function zuPferd")]
s=open('seite.html').read().replace('/*MOTOR*/',e+aw).replace('/*BOX*/',open('box.json').read()).replace('/*KAMPF*/',re.sub(r"if\(typeof module.*","",open('kampf.js').read()))
open('schlacht.html','w').write(s)
# nur benötigte Teile
d=open('../../proben/ruestkammer.html').read();a=d.index('type="application/json">')+24;D=json.loads(d[a:d.index('</script>',a)])
TR=[(3,4,3,1,2),(1,1,0,2,0),(4,5,3,3,2),(0,0,0,0,0),(6,6,3,3,4),(3,0,0,1,4),(6,3,1,1,4),(2,1,1,0,4),(3,5,3,1,4),(0,3,0,0,4),(9,10,5,5,3),(8,6,4,4,3),(3,3,2,1,0)]
n={'schaerpe','ruecken1','speer','hellebarde','schwert','lanze','bogen','pfeil','armbrust','bolzen','koecher','bolzenkoecher'}
for k,ru,a,b,sc in TR:n|={f'kopf{k+1}',f'rumpf{ru+1}',f'ober{a+1}',f'unter{a+1}',f'schenkel{b+1}',f'schaft{b+1}',f'fuss{b+1}'}|({f'schild{sc+1}'} if sc<4 else set())
n|={x for x in D['teil'] if x.startswith('pf_')}
n={x for x in n if x in D['teil']}
I={k:v for k,v in D['img'].items() if (b:=re.sub(r'_(rot|blau|gruen|ocker|rand|braun|rappe|schimmel|fuchs)$','',k)) in n and not k.endswith(('_gruen','_ocker'))}
o=json.dumps({'teil':{k:D['teil'][k] for k in n},'img':I},separators=(',',':'))
s=s.replace('/*DATEN*/',o);open('index.html','w').write(s);print(len(n),'Teile',len(s)//1024,'KB')
