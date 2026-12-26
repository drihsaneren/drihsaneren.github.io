# 26 Aralık 2026 (3) turu sınaması. ./srv.sh python3 t_tur117.py [tr]
import asyncio, urllib.parse
from playwright.async_api import async_playwright
U="http://127.0.0.1:8765/"
P=[("gut-hastaligi","gout"),("dusuk-el","wrist-drop"),("bobrek-hastaligi-egzersiz","kidney-disease-exercise"),("ayak-bilegi-esneklik-testi","ankle-mobility-test"),("haftalik-hareket-plani","weekly-activity-planner")]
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
    for n in("ayak-bilegi-esneklik-testi","en/ankle-mobility-test"):
      g=await new(390); await g.goto(U+n+".html")
      async def setr(i,v): await g.evaluate("([i,v])=>{const e=document.getElementById(i);e.value=v;e.dispatchEvent(new Event('input'))}",[i,v])
      for r,l,a,x in((10,10,"40","f"),(12.5,9.5,"70","m"),(8,9.5,"60","f"),(5,4,"80",None)):
        await setr("ab-r",r); await setr("ab-l",l); await g.locator(f'#ab [data-g=age] [data-v="{a}"]').click()
        if x: await g.locator(f'#ab [data-g=sex] [data-v={x}]').click()
        print(n[:2],r,l,a,x,await g.locator("#ab .tk-out:visible").all_inner_texts())
      bad+=len(g.er); await g.close()
    for n in("haftalik-hareket-plani","en/weekly-activity-planner"):
      g=await new(390); await g.goto(U+n+".html"); R=g.locator("#hp [data-d]")
      msg=lambda: g.locator("#hp [data-m]:visible").all_inner_texts()
      print(await msg())
      await R.nth(0).locator("select").select_option("75"); await R.nth(1).locator("select").select_option("75"); print(await msg())
      await R.nth(0).locator("[data-k=s]").click(); await R.nth(3).locator("[data-k=s]").click(); print(await msg())
      await g.locator('#hp [data-a="1"]').click(); print(await msg()); await R.nth(2).locator("[data-k=b]").click(); await R.nth(5).locator("[data-k=b]").click(); print(await msg())
      await g.fill("#hp-if","x & y"); print(urllib.parse.unquote(await g.locator("#hp-wa").get_attribute("href")))
      await g.reload(); print("saklandı:",await g.locator("#hp-t").inner_text(),await g.locator("#hp-if").input_value()); bad+=(await g.locator("#hp-t").inner_text())!="150"
      await g.locator("#hp").screenshot(path=f"/tmp/hp_{n[:2]}.png")
      await g.locator("#hp-x").click(); print("temiz:",await g.locator("#hp-t").inner_text(),await g.locator("#hp-wa").is_visible()); bad+=len(g.er); await g.close()
    await b.close()
  print("sorun:",bad)
asyncio.run(main())
