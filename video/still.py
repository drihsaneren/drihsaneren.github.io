# still.py film zaman... -> tek sayfada kareler
import sys,base64,io,time
from playwright.sync_api import sync_playwright
from PIL import Image
n=sys.argv[1]; ts=[float(x) for x in sys.argv[2:]]
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1920}); g.on('pageerror',lambda e:print('HATA',e)); g.on('console',lambda m:print('K',m.text) if m.type=='error' else None)
    g.goto(f'file:///home/claude/video/film{n}.html'); g.evaluate('ready()'); ims=[]; t0=time.time()
    for t in ts: ims.append(Image.open(io.BytesIO(base64.b64decode(g.evaluate(f'shot({t},.9)').split(',')[1]))).resize((360,640),Image.LANCZOS))
    print('kare başına',round((time.time()-t0)/len(ts),3)); b.close()
per=6; rows=(len(ims)+per-1)//per; s=Image.new('RGB',(per*366,rows*646))
for i,im in enumerate(ims): s.paste(im,((i%per)*366,(i//per)*646))
s.save(f'/tmp/s/f{n}.png')
