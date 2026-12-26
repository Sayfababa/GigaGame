import os
j='\n'.join(open(f).read() for f in('kampf.js','ereignisse.js','reich.js'))
p='sprite.svg' if os.path.exists('sprite.svg') else '../icons/sprite.svg'
open('index.html','w').write(open('ui.html').read().replace('<!--SPRITE-->',open(p).read()).replace('/*KERN*/',j))
