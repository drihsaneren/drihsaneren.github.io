# 26 Aralık 2026 (4) turu sınaması. ./srv.sh python3 t_tur118.py [tr]
import asyncio, urllib.parse
from playwright.async_api import async_playwright
U="http://127.0.0.1:8765/"
P=[("polimiyalji-romatika","polymyalgia-rheumatica"),("diz-bursiti","prepatellar-bursitis"),("ampute-rehabilitasyonu","lower-limb-amputation-rehabilitation"),("kol-bukme-testi","arm-curl-test"),("baston-yurutec-ayari","cane-walker-height")]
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
    for n in("kol-bukme-testi","en/arm-curl-test"):
      g=await new(390); await g.goto(U+n+".html"); O=lambda: g.locator("#ac [data-o]:visible").all_inner_texts()
      async def pick(k,v): await g.locator(f'#ac [data-g={k}] [data-v="{v}"]').click()
      async def cnt(x):
        while int(await g.locator("#ac-v").inner_text())<x: await g.locator("#ac-p").click()
        while int(await g.locator("#ac-v").inner_text())>x: await g.locator("#ac-m").click()
      print(await O())
      for a,x,c,w,exp in(("65","f",11,"1","lo"),("65","f",12,"1","in"),("65","f",18,"1","in"),("65","f",19,"1","hi"),("90","m",14,"1","in"),("70","m",13,"1","lo"),("0","m",20,"1","own"),("70","f",15,"0","own")):
        await pick("age",a); await pick("sex",x); await pick("w",w); await cnt(c); k=await g.locator("#ac [data-o]:visible").evaluate_all("e=>e.map(x=>x.dataset.o)")
        if k!=[exp]: print("SORUN",a,x,c,w,k); bad+=1
        print(n[:2],a,x,c,w,await O())
      await g.locator("#ac-go").click(); await g.wait_for_timeout(1500); print(await g.locator("#ac-cue").inner_text()); await g.locator("#ac-go").click(); print(await g.locator("#ac-cue").inner_text(),await g.locator("#ac-n").inner_text())
      await g.locator("#ac-go").click(); await g.wait_for_timeout(36000); c=await g.locator("#ac-cue").inner_text(); print(c,await g.locator("#ac-n").inner_text()); bad+=(await g.locator("#ac-n").inner_text())!="0"
      bad+=len(g.er); await g.close()
    for n in("baston-yurutec-ayari","en/cane-walker-height"):
      g=await new(390); await g.goto(U+n+".html")
      for v in "rlb": await g.locator(f'#bt [data-g=leg] [data-v={v}]').click(); print(v,await g.locator("#bt [data-l]:visible").all_inner_texts())
      for w,c,exp in(("85","85.5","ok"),("85","90.5","long"),("85","82","short"),("85","9","bad"),("85","","none")):
        await g.fill("#bt-w",w); await g.fill("#bt-c",c); k=await g.locator("#bt [data-b]:visible").evaluate_all("e=>e.map(x=>x.dataset.b)"); print(k,await g.locator("#bt [data-b]:visible").all_inner_texts())
        if k!=[exp]: print("SORUN",w,c,k); bad+=1
      for v in("up","dn","wk","flat"): await g.locator(f'#bt [data-g=how] [data-v={v}]').click(); bad+=await g.locator("#bt ol:visible").count()!=1
      bad+=len(g.er); await g.close()
    await b.close()
  print("sorun:",bad)
asyncio.run(main())
