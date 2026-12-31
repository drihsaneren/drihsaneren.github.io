# -*- coding: utf-8 -*-
# Yürüyüş, Postür, Ortez-protez kategorileri (30 Aralık 2026): ortak yardımcılar.
# T("TR", "EN"): TR metni döndürür, çifti çeviri belleği için biriktirir (yp_dump() -> i18n/todo|done/tur124.json).
YP_PAIRS = {}
YP_WA = {}
YP_DATE = "30 Aralık 2026"
def T(tr, en):
    YP_PAIRS[tr] = en
    return tr
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rig_part.py"), encoding="utf-8").read())
YP_CSS = """
  .lab{position:relative;border:1px solid var(--line-strong);border-radius:20px;overflow:hidden;background:radial-gradient(70% 90% at 50% 100%,rgba(226,171,71,.13),transparent 65%),radial-gradient(90% 90% at 50% 0%,rgba(143,164,118,.16),transparent 70%),#182316;box-shadow:0 24px 60px rgba(0,0,0,.28)}
  .lab canvas{display:block;width:100%;height:460px;touch-action:pan-y}
  @media (max-width:640px){.lab{border-radius:16px;margin-inline:-6px}.lab canvas{height:360px}}
  .lab-bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;padding:12px 14px;border-top:1px solid var(--line)}
  .lab-bar .sp{flex:1}
  .lab button,.yp-tabs button{all:unset;box-sizing:border-box;cursor:pointer;padding:9px 14px;border-radius:999px;border:1px solid var(--line-strong);font-size:14px;line-height:1.2;color:var(--ink-soft);text-align:center;-webkit-tap-highlight-color:transparent}
  .lab button:hover,.yp-tabs button:hover{color:var(--ink);border-color:var(--foil)}
  .lab button[aria-pressed="true"],.yp-tabs button[aria-pressed="true"]{background:var(--foil);border-color:var(--foil);color:var(--ground);font-weight:600}
  .lab button:focus-visible,.yp-tabs button:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
  .lab input[type=range],.yp-r input{width:100%;accent-color:var(--gold);height:28px;margin:0}
  .lab-n{margin:10px 2px 0;font-size:13px;color:var(--muted);max-width:none}
  .yp-tabs{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 16px}
  .pan{padding:20px 22px;border:1px solid var(--line);border-radius:16px;background:var(--ground-2)}
  .pan h3{font-size:24px;color:var(--ink)}
  .pan .pk{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--foil);font-weight:600;margin:0 0 4px}
  .pan dl{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px 22px;margin:14px 0 0}
  .pan dt{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);font-weight:600;margin-bottom:4px}
  .pan dd{margin:0;font-size:16px;line-height:1.5;color:var(--ink-soft)}
  @media (max-width:760px){.pan dl{grid-template-columns:1fr;gap:12px}.pan{padding:18px 16px}}
  .big{font-family:var(--display);font-size:clamp(27px,5vw,42px);line-height:1.18;max-width:24ch;margin:0 0 14px;color:var(--ink);text-wrap:balance}
  .cards3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
  .cards2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
  @media (max-width:900px){.cards3{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:640px){.cards3,.cards2{grid-template-columns:minmax(0,1fr)}}
  .cd{padding:18px;border:1px solid var(--line);border-radius:14px;background:var(--ground-2)}
  .cd h3{font-size:20px;margin-bottom:6px}
  .cd p{margin:0 0 8px;font-size:15.5px;line-height:1.55;color:var(--ink-soft)}
  .cd p:last-child{margin-bottom:0}
  .cd .pk{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--foil);font-weight:600;margin:0 0 4px}
  .ev{display:inline-block;padding:3px 10px;border-radius:999px;border:1px solid var(--line-strong);font-size:12.5px;color:var(--foil);line-height:1.4}
  .ev.w{border-color:rgba(236,229,207,.3);color:var(--muted)}
  .stp{list-style:none;counter-reset:s;margin:0;padding:0;display:grid;gap:0;max-width:820px}
  .stp li{counter-increment:s;position:relative;padding:0 0 22px 58px;color:var(--ink-soft)}
  .stp li::before{content:counter(s);position:absolute;left:0;top:-2px;width:38px;height:38px;border-radius:50%;display:grid;place-items:center;font-family:var(--display);font-size:20px;color:var(--ground);background:var(--foil)}
  .stp li:not(:last-child)::after{content:"";position:absolute;left:18px;top:40px;bottom:2px;width:2px;background:var(--line)}
  .stp b{display:block;color:var(--ink);font-weight:600;font-size:18px;margin-bottom:2px}
  .cmpT{width:100%;border-collapse:collapse;font-size:15.5px}
  .cmpT th{text-align:left;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);font-weight:600;padding:8px 12px 8px 0;border-bottom:1px solid var(--line-strong)}
  .cmpT td{vertical-align:top;padding:12px 14px 12px 0;border-bottom:1px solid var(--line);color:var(--ink-soft)}
  .cmpT td:first-child{color:var(--ink);font-weight:600}
  @media (max-width:760px){.cmpT thead{display:none}.cmpT tr{display:block;padding:12px 0;border-bottom:1px solid var(--line)}.cmpT td{display:block;border:0;padding:2px 0}.cmpT td:first-child{font-family:var(--display);font-weight:400;font-size:20px}.cmpT td[data-l]{padding:6px 0}.cmpT td[data-l]::before{content:attr(data-l);display:block;color:var(--muted);font-size:12px;letter-spacing:.1em;text-transform:uppercase;font-weight:600}}
  body.yp-on #fab{opacity:0;visibility:hidden;pointer-events:none}
"""
YP_FAB = "  if ('IntersectionObserver' in window) new IntersectionObserver(function(e){ document.body.classList.toggle('yp-on', e[e.length - 1].isIntersecting); }, {rootMargin:'-25% 0px -10% 0px'}).observe(document.querySelector('.lab'));\n"
def yp_js(body):
    return "<script>\n(function(){\n" + RIG_JS + "\n" + body + YP_FAB + "})();\n</script>\n"
def yp_head(eye, h1, lede, extra=""):
    return f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">{eye}</p>
    <h1>{h1}</h1>
    <p class="lede">{lede}</p>
    <p class="meta">Son güncelleme: {YP_DATE}</p>{extra}
  </div>
</header>
'''
def yp_stats(rows):
    return '<section>\n    <div class="wrap">\n      <div class="stats">\n' + "\n".join(f'        <div class="stat"><b>{b}</b><span>{s}</span></div>' for b, s in rows) + '\n      </div>\n    </div>\n  </section>'
def sec(inner, id="", cls="wrap"):
    return f'<section{" id=" + chr(34) + id + chr(34) if id else ""}>\n    <div class="{cls}">\n{inner}\n    </div>\n  </section>'
def h2(t, soft="", eye=""):
    return (f'<p class="eyebrow">{eye}</p>\n' if eye else "") + f'<h2>{t}</h2>\n' + (f'<p class="soft">{soft}</p>\n' if soft else "")
def dots(items, cls="dots"):
    return f'<ul class="{cls}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
def cards(items, cls="cards3"):
    """items: (üst etiket ya da '', başlık, metin[, alt etiket html])"""
    return f'<div class="{cls}">' + "".join(f'<div class="cd">{"<p class=pk>" + k + "</p>" if k else ""}<h3>{t}</h3><p>{x}</p>{r[0] if r else ""}</div>' for k, t, x, *r in items) + "</div>"
def steps(items):
    return '<ol class="stp">' + "".join(f"<li><b>{b}</b><span>{t}</span></li>" for b, t in items) + "</ol>"
def ctab(head, rows):
    return ('<table class="cmpT"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>" +
            "".join("<tr>" + "".join(f'<td{" data-l=" + chr(34) + head[i] + chr(34) if i else ""}>{c}</td>' for i, c in enumerate(r)) + "</tr>" for r in rows) + "</tbody></table>")
def yp_end(faqs, cta, src, after=""):
    return (sec(h2("Sık sorulan sorular") + faq(faqs) + after + "\n" + CTA_CARD(*cta), "sss") + "\n  " +
            sec('<p class="eyebrow">Kaynaklar</p>\n' + src_list(src), "", "wrap col sources"))
def yp_dump():
    """Yalnızca bellekte henüz olmayan çiftleri yazar; eski çevirileri ezmez."""
    import json, glob
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "i18n"); old = set(); todo = []; done = {}
    for f in glob.glob(d + "/todo/*.json"):
        if os.path.basename(f) in ("tur124.json",) or not os.path.exists(d + "/done/" + os.path.basename(f)): continue
        dn = json.load(open(d + "/done/" + os.path.basename(f), encoding="utf-8"))
        old |= {x["tr"] for x in json.load(open(f, encoding="utf-8")) if x.get("kind", "text") == "text" and x["id"] in dn}
    for i, (tr, en) in enumerate((a, b) for a, b in YP_PAIRS.items() if a not in old):
        k = f"tur124-{i}"; todo.append({"id": k, "kind": "text", "tr": tr}); done[k] = en
    for i, (tr, en) in enumerate(YP_WA.items()):
        k = f"tur124-w{i}"; todo.append({"id": k, "kind": "wa", "tr": tr}); done[k] = en
    json.dump(todo, open(d + "/todo/tur124.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(done, open(d + "/done/tur124.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
S_KIM = "Kim IJ, Gallagher MJ, Speckman RA. " + ext("https://now.aapmr.org/biomechanics-normal-gait/", "Biomechanics of normal gait") + ". PM&amp;R KnowledgeNow, AAPM&amp;R. Updated 20 March 2025."
S_BRAD = "Bradley SM, Hernandez CR. " + ext("https://www.aafp.org/pubs/afp/issues/2011/0815/p405.html", "Geriatric assistive devices") + ". Am Fam Physician. 2011;84(4):405–411."
S_DING = "Ding D, Nguyen B, Nau T, et al. " + ext("https://www.thelancet.com/journals/lanpub/article/PIIS2468-2667(25)00164-1/fulltext", "Daily steps and health outcomes in adults: a systematic review and dose-response meta-analysis") + ". Lancet Public Health. 2025;10(8):e668–e681."
S_STUD = "Studenski S, Perera S, Patel K, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC3080184/", "Gait speed and survival in older adults") + ". JAMA. 2011;305(1):50–58."
S_VEL = "Martínez-Velilla N, Casas-Herrero A, Zambom-Ferraresi F, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC6583412", "Effect of exercise intervention on functional decline in very elderly patients during acute hospitalization: a randomized clinical trial") + ". JAMA Intern Med. 2019;179(1):28–36."
S_LLO = "Gronda A, Chen C, Abraham S, Avancena G, Portugal S. " + ext("https://now.aapmr.org/lower-limb-orthotics-therapeutic-footwear/", "Lower limb orthotics and therapeutic footwear") + ". PM&amp;R KnowledgeNow, AAPM&amp;R. Updated 10 September 2026."
S_SPO = "Vemuri A, Kou A. " + ext("https://now.aapmr.org/cervical-thoracic-and-lumbosacral-orthoses/", "Cervical, thoracic and lumbosacral orthoses") + ". PM&amp;R KnowledgeNow, AAPM&amp;R. Updated 5 February 2025."
S_ULO = "Morgan MI, Gupta K, Clark M. " + ext("https://now.aapmr.org/upper-limb-orthotics/", "Upper limb orthotics") + ". PM&amp;R KnowledgeNow, AAPM&amp;R. Updated 20 November 2025."
S_NICE = "National Institute for Health and Care Excellence. " + ext("https://www.nice.org.uk/guidance/ng59", "Low back pain and sciatica in over 16s: assessment and management (NG59)") + ". 2016, updated 2020."
S_PF11 = "Pfeifer M, Kohlwey L, Begerow B, Minne HW. " + ext("https://pubmed.ncbi.nlm.nih.gov/21681065/", "Effects of two newly developed spinal orthoses on trunk muscle strength, posture, and quality-of-life in women with postmenopausal osteoporosis: a randomized trial") + ". Am J Phys Med Rehabil. 2011;90(10):805–815."
S_KAI = "Kaijser Alin C, Uzunel E, Grahn Kronhed AC, et al. " + ext("https://pubmed.ncbi.nlm.nih.gov/30623268/", "Effect of treatment on back pain and back extensor strength with a spinal orthosis in older women with osteoporosis: a randomized controlled trial") + ". Arch Osteoporos. 2019;14(1):5."
S_BANS = "Bansal S, Katzman WB, Giangregorio LM. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC3997126", "Exercise for improving age-related hyperkyphotic posture: a systematic review") + ". Arch Phys Med Rehabil. 2014;95(1):129–140."
S_REG = "Türkiye İlaç ve Tıbbi Cihaz Kurumu. " + ext("https://www.lexpera.com.tr/mevzuat/yonetmelikler/ismarlama-protez-ve-ortez-merkezleri-ile-isitme-cihazi-merkezleri-hakkinda-yonetmelik", "Ismarlama Protez ve Ortez Merkezleri ile İşitme Cihazı Merkezleri Hakkında Yönetmelik") + ". Resmî Gazete, 24 Eylül 2011, sayı 28064; son değişiklik 18 Ağustos 2023, sayı 32283."
YP_PAIRS[S_REG] = S_REG.replace("Türkiye İlaç ve Tıbbi Cihaz Kurumu. ", "Turkish Medicines and Medical Devices Agency. ").replace("; son değişiklik 18 Ağustos 2023, sayı 32283", "; last amended 18 August 2023, no. 32283").replace("Ismarlama Protez ve Ortez Merkezleri ile İşitme Cihazı Merkezleri Hakkında Yönetmelik", "Regulation on custom prosthesis and orthosis centres and hearing aid centres").replace("Resmî Gazete, 24 Eylül 2011, sayı 28064", "Official Gazette, 24 September 2011, no. 28064 (in Turkish)")
S_JOB = "Sağlık Bakanlığı. " + ext("https://resmigazete.gov.tr/eskiler/2014/05/20140522-14.htm", "Sağlık Meslek Mensupları ile Sağlık Hizmetlerinde Çalışan Diğer Meslek Mensuplarının İş ve Görev Tanımlarına Dair Yönetmelik") + ". Resmî Gazete, 22 Mayıs 2014, sayı 29007."
YP_PAIRS[S_JOB] = S_JOB.replace("Sağlık Bakanlığı. ", "Ministry of Health of Turkey. ").replace("Sağlık Meslek Mensupları ile Sağlık Hizmetlerinde Çalışan Diğer Meslek Mensuplarının İş ve Görev Tanımlarına Dair Yönetmelik", "Regulation on the job descriptions of health professionals").replace("Resmî Gazete, 22 Mayıs 2014, sayı 29007", "Official Gazette, 22 May 2014, no. 29007 (in Turkish)")
T("Sık sorulan sorular", "Frequently asked questions"); T("Kaynaklar", "Sources")
