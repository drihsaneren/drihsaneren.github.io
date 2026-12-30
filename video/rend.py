# rend.py film başlangıç bitiş çıktı (kare numaraları)
import sys,base64,subprocess,os,time
from playwright.sync_api import sync_playwright
n,a,b,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; tmp=out.replace('.mp4','.tmp.mp4')
ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','mjpeg','-framerate','30','-i','-','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','medium','-crf','17','-profile:v','high','-g','60','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-threads','1',tmp],stdin=subprocess.PIPE)
with sync_playwright() as p:
    br=p.chromium.launch(); g=br.new_page(viewport={'width':1080,'height':1920}); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.goto(f'file:///home/claude/video/film{n}.html'); g.evaluate('ready()'); t0=time.time()
    for i in range(max(0,a-1),b):
        d=g.evaluate(f'shot({i}/30,.95)')
        if i>=a: ff.stdin.write(base64.b64decode(d.split(',')[1]))
        if i%200==0: print(n,i,round(time.time()-t0),flush=True)
    br.close()
ff.stdin.close(); r=ff.wait(); print('bitti',n,a,b,r,er[:2],round(time.time()-t0)); 
if r==0 and not er: os.replace(tmp,out)
