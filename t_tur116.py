# 26 Aralık 2026 turu sınaması: 5 sayfa TR+EN taşma/bağlantı/yasak kelime + iki aracın akışı. ./srv.sh python3 t_tur116.py
import asyncio, urllib.parse
from playwright.async_api import async_playwright
U="http://127.0.0.1:8765/"
P=[("boyunda-omurilik-basisi","degenerative-cervical-myelopathy"),("ayak-basparmagi-kireclenmesi","hallux-rigidus"),("dusuk-ayak","foot-drop"),("topuk-kaldirma-testi","heel-raise-test"),("ev-guvenligi","home-safety-checklist")]
async def main():
  bad=0
  async with async_playwright() as p:
    b=await p.chromium.launch()
    async def new(vw):
      g=await b.new_page(viewport={"width":vw,"height":900}); g.er=[]
      g.on("pageerror",lambda e:g.er.append(str(e)))
      await g.route("**/*",lambda r:r.continue_() if r.request.url.startswith(U) else r.abort()); return g
    L=[x for t,e in P for x in(t,"en/"+e)]+["bilgi","en/health-library","index","en/index","yenilikler","en/medical-advances"]
    for n in L:
      for vw in(360,390,1366,1440):
        g=await new(vw); await g.goto(U+n+".html"); await g.wait_for_timeout(350)
        o=await g.evaluate("document.documentElement.scrollWidth-document.documentElement.clientWidth")
        if o>0 or g.er: print("SORUN",n,vw,o,g.er); bad+=1
        if vw==1366 and n in [x for t,e in P for x in(t,"en/"+e)]:
          h=await g.evaluate("[...document.querySelectorAll('a[href]')].map(a=>a.href).filter(h=>h.startsWith('http://127'))")
          for u in {x.split('#')[0] for x in h}:
            if (await g.request.get(u)).status!=200: print("KIRIK",n,u); bad+=1
          c=(await g.content()).lower()
          for w in("randevu","appointment","tel:","biruni"):
            if w in c: print("YASAK",n,w); bad+=1
        await g.close()
    for t,e in P:
      for lib,s in(("bilgi",t),("en/health-library",e),("index",t),("en/index",e)):
        g=await new(1366); await g.goto(U+lib+".html"); k=await g.locator(f'a[href="{s}.html"]').count(); print(lib,s,k); bad+=k<1; await g.close()
    for n in("topuk-kaldirma-testi","en/heel-raise-test"):
      g=await new(390); await g.goto(U+n+".html")
      go=g.locator("#tk-go"); cue=g.locator("#tk-cue")
      await go.click(); await g.wait_for_timeout(1200); await go.click(); print(n,"erken:",await cue.inner_text(),await g.locator("#tk-r").inner_text())
      await go.click(); await g.wait_for_timeout(9300); await go.click(); a=await g.locator("#tk-r").inner_text(); print("sağ",a,await cue.inner_text()); bad+=a!="3"
      # hızlı saat: 40 sn ileri
      await g.evaluate("(()=>{const o=performance.now.bind(performance);window.__k=0;performance.now=()=>o()+window.__k})()")
      await g.locator('[data-g=leg] [data-v=l]').click(); await go.click(); await g.evaluate("window.__k=43000"); await g.wait_for_timeout(200); await go.click()
      print("sol",await g.locator("#tk-l").inner_text(),await cue.inner_text())
      for q in("[data-g=age] [data-v=o]","[data-g=age] [data-v=y]","[data-g=sex] [data-v=m]"):
        await g.locator(q).click(); print("  ",await g.locator(".tk-out:visible").all_inner_texts())
      await g.locator("#tk").screenshot(path=f"/tmp/tk_{n[:2]}.png"); print(g.er); await g.close()
    for n in("ev-guvenligi","en/home-safety-checklist"):
      g=await new(390); await g.goto(U+n+".html"); it=g.locator("#eg [data-i]"); k=await it.count()
      for i in range(k): await it.nth(i).locator('[data-v="0"]').click()
      print(n,k,"ok:",await g.locator("#eg-ok").is_visible())
      for i in(1,15): await it.nth(i).locator('[data-v="1"]').click()
      print(await g.locator("#eg-l li").all_inner_texts(), await g.locator("#eg-ok").is_visible())
      print(urllib.parse.unquote(await g.locator("#eg-wa").get_attribute("href")))
      await g.locator(".eg-sum").screenshot(path=f"/tmp/eg_{n[:2]}.png"); print(g.er); await g.close()
    g=await new(1366); await g.goto(U+"en/foot-drop.html"); await g.wait_for_timeout(1500); await g.locator("#egzersizler").screenshot(path="/tmp/x2.png")
    await b.close()
  print("sorun:",bad)
asyncio.run(main())
