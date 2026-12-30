import sys,base64,io
from playwright.sync_api import sync_playwright
from PIL import Image
L=[a.split(':') for a in sys.argv[1:]]; ims=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,t in L:
        g=b.new_page(viewport={'width':1080,'height':1920}); g.goto(f'file:///home/claude/video/film{n}.html'); g.evaluate('ready()'); ims.append(Image.open(io.BytesIO(base64.b64decode(g.evaluate(f'shot({t},.95)').split(',')[1]))).resize((720,1280),Image.LANCZOS)); g.close()
    b.close()
s=Image.new('RGB',(726*len(ims),1280))
for i,im in enumerate(ims): s.paste(im,(i*726,0))
s.save('/tmp/s/big.png')
