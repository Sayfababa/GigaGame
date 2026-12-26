j='\n'.join(open(f).read() for f in('kampf.js','ereignisse.js','reich.js'))
open('index.html','w').write(open('ui.html').read().replace('<!--SPRITE-->','').replace('/*KERN*/',j))
