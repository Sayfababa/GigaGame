import base64,io
from PIL import Image
def j(n,b,q=80,f='WEBP'):
    i=Image.open(n+'.png');i=i.resize((b,round(i.height*b/i.width)),Image.LANCZOS);o=io.BytesIO();i.save(o,f,quality=q);return'data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
F=lambda n:'data:font/woff2;base64,'+base64.b64encode(open('../buch/'+n,'rb').read()).decode()
h=open('seite.html').read()
for k,v in dict(BURG=j('burg',840),SCHMIED=j('schmied',760),WACHT=j('wacht',760),RAND=j('rand',800),A5=F('a500.woff2'),A8=F('a800.woff2')).items():h=h.replace('%%'+k+'%%',v)
open('index.html','w').write(h);print(len(h)//1024,'KB')
