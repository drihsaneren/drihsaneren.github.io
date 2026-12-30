# -*- coding: utf-8 -*-
"""30 Aralık 2026: Yürüyüş, Postür ve core, Ortez ve protez kategorileri (yalnızca Bilgi köşesi; ana sayfa bölümü değişmez).
python3 reg_yp.py (idempotent). Yeni sayfa eklerken PAGES'e satır ekleyin."""
import re, os
B = "build_pages.py"; s = open(B, encoding="utf-8").read()
def once(anchor, new, after=True):
    global s
    if new.strip() in s: return
    assert s.count(anchor) == 1, (s.count(anchor), anchor[:80])
    i = s.index(anchor) + (len(anchor) if after else 0); s = s[:i] + new + s[i:]
PARTS = ["yp_common.py", "yp1_part.py", "yp2_part.py", "yp3_part.py", "yp4_part.py", "yp5_part.py", "yp6_part.py", "yp7_part.py", "yp9_part.py", "yp8_part.py", "yp_kart.py"]
prev = "self21_part.py"
for p in PARTS:
    if not os.path.exists(p): continue
    if f'"{p}"' not in s:
        assert s.count(f'"{prev}", ') + s.count(f'"{prev}")') == 1, prev
        s = s.replace(f'"{prev}"', f'"{prev}", "{p}"', 1)
    prev = p
def th(x): return '<svg viewBox="0 0 320 150" aria-hidden="true">' + x + '</svg>'
GR = 'fill="none" stroke="#8fa476" stroke-linecap="round" stroke-linejoin="round"'
GO = 'fill="none" stroke="#e2ab47" stroke-linecap="round" stroke-linejoin="round"'
FL = '<path d="M30 138 H290" stroke="#ece5cf" stroke-opacity=".3" stroke-width="3" stroke-linecap="round"/>'
def walker(x, o, c="#8fa476", w=6):
    return f'<g transform="translate({x} 0)" fill="none" stroke="{c}" stroke-opacity="{o}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"><circle cx="4" cy="24" r="9" fill="{c}" fill-opacity="{o}" stroke="none"/><path d="M2 38 L0 78 L20 106 L30 134 L42 131 M0 78 L-8 108 L-28 128 L-20 136 M2 46 L-14 66 L-8 82 M2 46 L20 62 L32 60"/></g>'
PAGES = [ # sabit, kısa ad, dosya, EN, tür, başlık, kart metni, hap, çizim, kategori, ilgili
 ("C_GF", "GF", "yuruyus-fazlari.html", "gait-phases.html", "Yürüyüş", "Bir adımın sekiz fazı", "Figürü yürütün, durdurun, içine bakın: hangi anda hangi kas çalışır, ağırlık merkezi nasıl ilerler?", "Yürüyüşün fazları",
  th(FL + walker(74, .25, "#e2ab47", 3) + walker(116, .45, "#e2ab47", 3) + walker(158, .7, "#e2ab47", 3) + walker(216, 1)), "Y", ["yurumek-neden-onemli.html", "yuruyus-analizi.html", "hastayi-yurutmek.html", "yurume-hizi-testi.html"]),
 ("C_WHY", "WHY", "yurumek-neden-onemli.html", "why-walking-matters.html", "Yürüyüş", "Yürümek vücutta neyi değiştirir?", "Kalpten bağırsağa, beyinden lenfe on uzmanlık alanı ve her birinin arkasındaki araştırma.", "Yürümenin faydaları",
  th(FL + walker(160, 1) + f'<circle cx="160" cy="75" r="60" {GO} stroke-width="2.5" stroke-dasharray="3 9"/><g fill="#e2ab47"><circle cx="106" cy="50" r="7"/><circle cx="216" cy="54" r="7"/><circle cx="102" cy="98" r="7"/><circle cx="218" cy="100" r="7"/><circle cx="160" cy="58" r="6"/></g>'), "Y", ["yuruyus-fazlari.html", "adim-hedefi.html", "tempolu-yuruyus.html", "yemek-sonrasi-yuruyus.html"]),
 ("C_HW", "HW", "hastayi-yurutmek.html", "helping-someone-walk.html", "Yürüyüş", "Bir hastayı nasıl yürütürüz?", "Korse, yürüteç, baston: hepsi bir destek. Denge laboratuvarında açıp kapatın, farkı görün.", "Hastayı yürütmek",
  th(FL + walker(128, 1) + f'<path d="M168 64 H204 L212 136 M172 64 L166 136 M168 98 H208" {GO} stroke-width="5"/>'), "Y", ["baston-yurutec-ayari.html", "ortez-protez.html", "dusme-onleme.html", "ev-guvenligi.html"]),
 ("C_GA", "GA", "yuruyus-analizi.html", "gait-analysis.html", "Yürüyüş", "Kişiye özel yürüyüş analizi", "Nedir, nasıl yapılır, beş çeşidi neyi ölçer? Kanıt nerede güçlü, nerede satış cümlesi?", "Yürüyüş analizi",
  th(FL + walker(112, .9) + f'<path d="M176 40 H292 M176 72 H292 M176 104 H292" stroke="#ece5cf" stroke-opacity=".25" stroke-width="2"/><path d="M178 60 C196 30 208 30 222 58 S252 92 290 44" {GO} stroke-width="4"/><path d="M178 100 C200 100 206 62 226 66 S262 116 290 92" {GR} stroke-width="4"/>'), "Y", ["yuruyus-fazlari.html", "kisiye-ozel-tabanlik.html", "yurume-hizi-testi.html", "kalk-yuru-testi.html"]),
 ("C_PO", "PO", "postur.html", "posture.html", "Postür ve core", "Duruş atölyesi", "Baş, sırt ve bel ayarlarıyla oynayın, yükün nereye kaydığını görün. Duruşu güçlendiren altı hareket.", "Duruş atölyesi",
  th(FL + f'<path d="M160 12 V138" {GO} stroke-width="2.5" stroke-dasharray="3 8"/><circle cx="166" cy="26" r="13" fill="#8fa476"/><path d="M162 42 C148 56 152 70 160 82 C166 92 158 98 156 104 L160 136 H176 M162 50 L170 78 L176 98" {GR} stroke-width="8"/>'), "P", ["core-bolgesi.html", "kambur-durus.html", "masa-basi.html", "yuruyus-fazlari.html"]),
 ("C_CO", "CO", "core-bolgesi.html", "core-stability.html", "Postür ve core", "Core bölgesi: gövdenin çekirdeği", "Core nedir, kelime nereden gelir, kolunuz kalkmadan önce bedeniniz neye hazırlanır? Egzersizleriyle.", "Core bölgesi",
  th(f'<ellipse cx="160" cy="34" rx="52" ry="13" {GO} stroke-width="4"/><ellipse cx="160" cy="118" rx="52" ry="13" {GO} stroke-width="4"/><path d="M108 34 C98 62 98 90 108 118 M212 34 C222 62 222 90 212 118" {GR} stroke-width="6"/><path d="M160 46 V106" stroke="#ece5cf" stroke-opacity=".8" stroke-width="9" stroke-dasharray="8 5"/><circle cx="160" cy="76" r="26" fill="rgba(226,171,71,.25)"/>'), "P", ["postur.html", "kinetik-zincir.html", "bel-agrisi.html", "karin-kasi-ayrilmasi.html"]),
 ("C_KZ", "KZ", "kinetik-zincir.html", "kinetic-chain.html", "Postür ve core", "Kinetik zincir ve egzersiz türleri", "Açık ve kapalı zincir, fonksiyonel egzersiz, aerobik, kalistenik: ne demek, ne işe yarar?", "Kinetik zincir",
  th(FL + f'<path d="M64 134 L92 104 L84 74 L112 48 L158 40 L206 26" {GR} stroke-width="8"/><g fill="#e2ab47"><circle cx="64" cy="134" r="8"/><circle cx="92" cy="104" r="8"/><circle cx="84" cy="74" r="8"/><circle cx="112" cy="48" r="8"/><circle cx="158" cy="40" r="8"/><circle cx="206" cy="26" r="8"/></g><path d="M222 20 L262 8" {GO} stroke-width="4" stroke-dasharray="4 7"/>'), "P", ["core-bolgesi.html", "guc-devresi.html", "on-capraz-bag.html", "tenisci-dirsegi.html"]),
 ("C_OP", "OP", "ortez-protez.html", "orthoses-prostheses.html", "Ortez ve protez", "Destek atlası: ortez ve protez", "Boyunluktan yürüme cihazına, korseden proteze: ne işe yarar, ne zaman gerekir, nelere dikkat edilir?", "Ortez ve protez atlası",
  th(FL + f'<circle cx="160" cy="22" r="12" fill="#8fa476"/><path d="M160 40 V84 M136 46 H184 M136 46 L126 88 M184 46 L194 88 M150 86 L146 136 M170 86 L174 108" {GR} stroke-width="9"/><path d="M143 58 H177 M143 74 H177" {GO} stroke-width="6"/><path d="M174 108 V130 H190" {GO} stroke-width="7"/><path d="M148 36 H172" {GO} stroke-width="6"/>'), "O", ["kisiye-ozel-tabanlik.html", "hastayi-yurutmek.html", "ampute-rehabilitasyonu.html", "dusuk-ayak.html"]),
 ("C_TB", "TB", "kisiye-ozel-tabanlik.html", "custom-insoles.html", "Ortez ve protez", "Kişiye özel tabanlık", "Kime gerçekten yarar, hazır tabanlıktan farkı var mı, nasıl yapılır? Basınç haritasında deneyin.", "Kişiye özel tabanlık",
  th(f'<path d="M96 126 C78 126 74 108 84 92 C94 76 92 58 96 40 C100 20 132 20 134 44 C136 64 120 80 122 100 C124 118 112 126 96 126 Z" fill="rgba(143,164,118,.3)" stroke="#8fa476" stroke-width="5"/><g fill="#e2ab47"><circle cx="100" cy="108" r="13" fill-opacity=".8"/><circle cx="112" cy="46" r="13" fill-opacity=".7"/></g><path d="M170 112 C190 112 196 78 222 82 C246 86 262 104 288 102 L288 114 C262 118 190 122 170 120 Z" fill="rgba(226,171,71,.35)" stroke="#e2ab47" stroke-width="4" stroke-linejoin="round"/>'), "O", ["yuruyus-analizi.html", "topuk-dikeni.html", "duztabanlik.html", "diyabetik-noropati.html"]),
]
PAGES = [p for p in PAGES if f'page("{p[2]}"' in "".join(open(x, encoding="utf-8").read() for x in PARTS if os.path.exists(x))]
have = {p[2] for p in PAGES}
for c, k, href, en, kind, title, text, pill, svg, cat, rel in PAGES:
    if f"{c} = KC(" not in s:
        assert f"TH_{k} = " not in s, k
        i = s.index("\n", s.index("C_GC = KC(")) + 1
        s = s[:i] + f"TH_{k} = '''{svg}'''\n{c} = KC(\"{href}\", TH_{k}, \"{kind}\", \"{title}\", \"{text}\")\n" + s[i:]
    once("TOPICS = {\n", f'    "{href}": ("{kind}", "{title}"),\n')
    once("PILL = {\n", f'    "{href}": "{pill}",\n')
    m = re.search(r'^KOSE_PAGES = \{', s, re.M)
    if f'"{href}"' not in s[m.end():s.index("}", m.end())]: s = s[:m.end()] + f'"{href}", ' + s[m.end():]
    row = f'    "{href}": [' + ", ".join(f'"{x}"' for x in rel if x in have or os.path.exists("up40/" + x)) + "],"
    if not re.search(rf'^    "{re.escape(href)}": \[', s, re.M): once("RELATED = {\n", row + "\n")
    else: s = re.sub(rf'^    "{re.escape(href)}": \[[^\]]*\],', lambda m: row, s, count=1, flags=re.M)
for f, x in (("yurume-hizi-testi.html", "yuruyus-fazlari.html"), ("tempolu-yuruyus.html", "yurumek-neden-onemli.html"), ("adim-hedefi.html", "yurumek-neden-onemli.html"), ("baston-yurutec-ayari.html", "hastayi-yurutmek.html"), ("dusme-onleme.html", "hastayi-yurutmek.html"), ("kambur-durus.html", "postur.html"), ("masa-basi.html", "postur.html"), ("bel-agrisi.html", "core-bolgesi.html"), ("dusuk-ayak.html", "ortez-protez.html"), ("ampute-rehabilitasyonu.html", "ortez-protez.html"), ("topuk-dikeni.html", "kisiye-ozel-tabanlik.html"), ("duztabanlik.html", "kisiye-ozel-tabanlik.html")):
    if x not in have: continue
    m = re.search(rf'^    "{re.escape(f)}": \[([^\]]*)\]', s, re.M); assert m, f
    if f'"{x}"' not in m.group(1): s = s[:m.end() - 1] + f', "{x}"' + s[m.end() - 1:]
# --- hub: üç yeni kategori
L = {k: ", ".join(p[0] for p in PAGES if p[9] == k) for k in "YPO"}
BLOCK = f'''YUR = [{L["Y"]}]
YUR_R = [C_TEMPO, C_AH, C_YY, C_YH, C_TUG, C_BST, C_KIS]
POS = [{L["P"]}]
POS_R = [C_KY, C_BD, C_SCOLIOSIS, C_DESK, C_MOLA, C_BACK]
ORT = [{L["O"]}]
ORT_R = [C_AMP, C_DZ, C_FLAT, C_HEEL, C_CTS, C_DE]
'''
m = re.search(r'^YUR = .*?\nORT_R = [^\n]*\n', s, re.M | re.S)
if m: s = s[:m.start()] + BLOCK + s[m.end():]
else: once("def _kc_info(c):\n", BLOCK, after=False)

# --- bilgi.html: sekmeler, kategori blokları
CATS = [("yuruyus", "Yürüyüş", "YUR", "Adımın içini gösteren canlandırmalar, yürümenin vücuda etkisi, bir hastayı güvenle yürütmek ve kişiye özel analiz.", "Yürüyüşle ilgili testler ve araçlar"),
        ("postur-core", "Postür ve core", "POS", "Duruş, gövdenin çekirdeği ve gücün yerden ele yolculuğu: ne demek, neye yarar, evde nasıl çalışılır?", "Duruşla ilgili rehberler"),
        ("ortez-protez", "Ortez ve protez", "ORT", "Korseden proteze 53 desteğin özgün çizimli atlası, kişiye özel tabanlık ve güvenilir yeri tanımanın yolları. Marka adı yok.", "Desteklerin geçtiği rehberler")]
FN = '''def yp_cat(i, name, new, rel, text, more):
    """Büyük kategori bloğu (yürüyüş, postür, ortez): geniş kartlar + ilgili rehber hapları."""
    big = "".join('<a class="yb" href="' + _kc_info(c)[0] + '">' + _re.search(r"<svg.*?</svg>", c, _re.S).group(0) + "<span><h3>" + _kc_info(c)[1] + "</h3><p>" + _re.search(r"<p>(.*?)</p>", c, _re.S).group(1) + "</p></span></a>" for c in new)
    pills = "".join(f\'<a href="{h}">{PILL[h]}</a>\' for h, _ in map(_kc_info, rel))
    return f\'<div class="cat ypc" id="{i}">\\n        <h2>{name}</h2>\\n        <p>{text}</p>\\n        <div class="ybs">{big}</div>\\n        <div class="ybp"><span>{more}</span>{pills}</div>\\n      </div>\'
'''
CSS_H = '''HUB_CSS += """
  .ybs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
  .yb{display:grid;grid-template-columns:42% minmax(0,1fr);border:1px solid var(--line-strong);border-radius:18px;overflow:hidden;text-decoration:none;color:var(--ink);background:var(--ground-2);transition:transform .25s ease,box-shadow .25s ease,border-color .25s}
  .yb svg{width:100%;height:100%;min-height:150px;display:block;background:radial-gradient(90% 110% at 50% 100%,rgba(226,171,71,.2),transparent 70%),#182316}
  .yb span{padding:18px;display:block}
  .yb h3{font-size:22px;line-height:1.2;margin:0 0 6px}
  .yb p{margin:0;font-size:15px;line-height:1.5;color:var(--ink-soft)}
  .yb:hover{transform:translateY(-3px);border-color:var(--gold);box-shadow:0 16px 36px rgba(0,0,0,.3)}
  .yb:hover h3{color:var(--foil)}
  .ypc .yb:first-child:nth-last-child(odd){grid-column:1/-1}
  .ybp{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:16px}
  .ybp span{font-size:13px;color:var(--muted);margin-right:4px}
  .ybp a{border:1px solid var(--line);border-radius:999px;padding:6px 12px;font-size:14px;text-decoration:none;color:var(--ink-soft)}
  .ybp a:hover{color:var(--ink);border-color:var(--gold)}
  .tabs-s .ts,.tabs-s small{display:none}
  @media (max-width:760px){.ybs{grid-template-columns:minmax(0,1fr)}.yb{grid-template-columns:112px minmax(0,1fr)}.yb span{padding:14px}.yb h3{font-size:19px}.yb p{font-size:14px;line-height:1.45}.yb svg{min-height:104px}}
  @media (min-width:1200px){.tabs-s a{padding:7px 9px;font-size:13.5px}}
  @media (max-width:1199px){.tabs-s{display:flex;flex-wrap:wrap;gap:5px}.tabs-s a{flex:1 1 auto;justify-content:center;padding:7px 9px;font-size:12.5px}.tabs-s small{display:none}.tabs-s .tl{display:none}.tabs-s .ts{display:inline}.tabs-s a:last-child{margin-right:0}}
"""
'''
m = re.search(r'^def yp_cat\(.*?(?=^def agr_cards)', s, re.M | re.S)
if m: s = s[:m.start()] + FN + s[m.end():]
else: once("def agr_cards():\n", FN, after=False)
m = re.search(r'^HUB_CSS \+= """\n  \.ybs.*?^"""\n', s, re.M | re.S)
if m: s = s[:m.start()] + CSS_H + s[m.end():]
else: once('HUB_BODY = f"""<header class="page">\n', CSS_H, after=False)
SH = {"agrilar": "Hastalıklar", "rehabilitasyon": "Rehabilitasyon", "yuruyus": "Yürüyüş", "postur-core": "Postür, core", "ortez-protez": "Ortez, protez", "kendine-iyi-bak": "Kendine iyi bak", "tipta-yenilikler": "Bilim"}
TABS = [("agrilar", "Ağrılar ve hastalıklar", "len(AGR)"), ("rehabilitasyon", "Evde rehabilitasyon", "len(REHAB)")] + [(c[0], c[1], f"len({c[2]}) + len({c[2]}_R)") for c in CATS] + [("kendine-iyi-bak", "Kendine iyi bak", "len(SELF)"), ("tipta-yenilikler", "Bilim gündemi", "len(NEWS)")]
m = re.search(r'(    <div class="tabs-s">\n).*?(    </div>\n)', s, re.S)
s = s[:m.end(1)] + "".join(f'      <a href="#{i}"><span class="tl">{n}</span><span class="ts" aria-hidden="true">{SH[i]}</span><small>{{{k}}}</small></a>\n' for i, n, k in TABS) + s[m.start(2):]
blk = "".join(f'      {{yp_cat("{i}", "{n}", {v}, {v}_R, "{t}", "{mo}")}}\n' for i, n, v, t, mo in CATS)
m = re.search(r'(?:      \{yp_cat\([^\n]*\n)+', s)
if m: s = s[:m.start()] + blk + s[m.end():]
else: once('      <div class="cat" id="kendine-iyi-bak">\n', blk, after=False)
open(B, "w", encoding="utf-8").write(s)
M = "i18n_map.py"; t = open(M, encoding="utf-8").read()
for p in PAGES:
    if f'"{p[2]}":' not in t:
        a = '    "uc-kapi.html": "three-doors.html",\n'; assert t.count(a) == 1; t = t.replace(a, a + f'    "{p[2]}": "{p[3]}",\n')
open(M, "w", encoding="utf-8").write(t)
print("reg_yp tamam:", len(PAGES), "sayfa")
