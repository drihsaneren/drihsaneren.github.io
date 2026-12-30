# Yeni sayfaları TR+EN gezer: her düğmeye basar, hata, taşma, kırık iç bağlantı/çapa arar
import asyncio, re, os
from playwright.async_api import async_playwright
R=os.environ['REPO']
P="yuruyus-fazlari yurumek-neden-onemli hastayi-yurutmek yuruyus-analizi postur core-bolgesi kinetik-zincir kisiye-ozel-tabanlik ortez-protez bilgi".split()
E="gait-phases why-walking-matters helping-someone-walk gait-analysis posture core-stability kinetic-chain custom-insoles orthoses-prostheses health-library".split()
U=[x+".html" for x in P]+["en/"+x+".html" for x in E]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for w in (360,1366):
            for u in U:
                pg=await b.new_page(viewport={"width":w,"height":850})
                pg.on('pageerror',lambda e,u=u:print('HATA',w,u,e)); pg.on('console',lambda m,u=u:print('konsol',w,u,m.text) if m.type=='error' and 'ERR_' not in m.text else None)
                await pg.route("**/*", lambda r: r.abort() if not r.request.url.startswith("http://127.0.0.1") else r.continue_())
                await pg.goto("http://127.0.0.1:8765/"+u); await pg.wait_for_timeout(200)
                r=await pg.evaluate("""async()=>{const o=[];const bs=[...document.querySelectorAll('main button, main input[type=range], main details summary')];
                 for(const b of bs){ if(b.matches('input')){for(const v of [b.min,b.max]){b.value=v;b.dispatchEvent(new Event('input',{bubbles:true}));}} else b.click(); await new Promise(r=>setTimeout(r,12));
                  const s=document.documentElement.scrollWidth; if(s>innerWidth){o.push('TAŞMA '+s+' '+(b.textContent||b.id).slice(0,40)); break;} }
                 return [bs.length,o, [...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href')), [...document.querySelectorAll('canvas:not([aria-label]):not([aria-hidden])')].length]}""")
                if r[1] or r[3]: print(w,u,r[1],r[3])
                if w==360:
                    print(u,'düğme',r[0])
                    for h in set(r[2]):
                        if h.startswith(('http','mailto','tel','data')): 
                            continue
                        f,_,a=h.partition('#'); f=f.split('?')[0]
                        t=os.path.normpath(os.path.join(R,os.path.dirname(u),f)) if f else os.path.join(R,u)
                        if f in('','/'): t=os.path.join(R,u) if not f else R+'/index.html'
                        if os.path.isdir(t): t+='/index.html'
                        if not os.path.exists(t): print('KIRIK',u,h)
                        elif a and not re.search(rf'id="{re.escape(a)}"',open(t,encoding='utf-8').read()): print('ÇAPA YOK',u,h)
                await pg.close()
        await b.close()
asyncio.run(main())
