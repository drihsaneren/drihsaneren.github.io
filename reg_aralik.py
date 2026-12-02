# -*- coding: utf-8 -*-
"""1 Aralık 2026 turu: Görünmez Çanta (Kendine iyi bak, yıldızlı), Stres, boyun ve bel ağrısı rehberi (cond74),
Bilgi köşesi ağaç şemaları (agac_part.py). Kullanım: python3 reg_aralik.py  (tekrar çalıştırılırsa eklenenleri atlar).
reg_tur.py'deki yardımcılarla aynı mantık; çapa metinlerinin tek geçtiği denetlenir."""
import os, re

B = "build_pages.py"
s = open(B, encoding="utf-8").read()


def once(anchor, new, after=True):
    global s
    if new.strip() and new.strip() in s:
        return
    n = s.count(anchor)
    assert n == 1, f"çapa {n} kez geçiyor: {anchor[:70]!r}"
    i = s.index(anchor)
    s = s[:i + len(anchor)] + new + s[i + len(anchor):] if after else s[:i] + new + s[i:]


def add_to_set(name, item):
    global s
    m = re.search(rf'^{name} = \{{', s, re.M)
    line_end = s.index("\n", m.start())
    if f'"{item}"' in s[m.start():line_end]:
        return
    s = s[:m.end()] + f'"{item}", ' + s[m.end():]


def add_to_list_after(list_name, after_item, new_item):
    global s
    m = re.search(rf'^{list_name} = \[', s, re.M)
    line_end = s.index("\n", m.start())
    line = s[m.start():line_end]
    if re.search(rf'\b{new_item}\b', line):
        return
    assert line.count(after_item + ",") + line.count(after_item + "]") == 1, (list_name, after_item)
    line2 = re.sub(rf'\b{after_item}\b', f'{after_item}, {new_item}', line, count=1)
    s = s[:m.start()] + line2 + s[line_end:]


# ---------------------------------------------------------------- exec listesi (yalnızca var olan dosyalar)
prev = "cond73_part.py"
for part in ("canta_part.py", "cond74_part.py", "agac_part.py"):
    if os.path.exists(part) and f'"{part}"' not in s:
        once(f'"{prev}", ', f'"{part}", ')
    if f'"{part}"' in s:
        prev = part

# ---------------------------------------------------------------- Görünmez Çanta
TH_GC = ('<svg viewBox="0 0 320 150" aria-hidden="true"><path d="M60 140 H260" stroke="rgba(236,229,207,.3)" stroke-width="3" stroke-linecap="round"/>'
         '<circle cx="138" cy="34" r="12" fill="#8fa476"/>'
         '<path d="M138 48 C134 66 133 86 136 104 M136 104 L128 138 M136 104 L148 138 M137 60 L128 84 L133 104" fill="none" stroke="#8fa476" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
         '<rect x="146" y="48" width="50" height="62" rx="13" fill="rgba(216,178,94,.06)" stroke="#d8b25e" stroke-width="2.5" stroke-dasharray="6 5"/>'
         '<g fill="rgba(236,229,207,.6)"><ellipse cx="160" cy="64" rx="6" ry="4.6"/><ellipse cx="176" cy="63" rx="6" ry="4.6"/><ellipse cx="168" cy="77" rx="6" ry="4.6"/>'
         '<ellipse cx="156" cy="90" rx="6" ry="4.6"/><ellipse cx="182" cy="88" rx="6" ry="4.6"/></g>'
         '<ellipse cx="214" cy="40" rx="6" ry="4.6" fill="rgba(236,229,207,.38)"/><ellipse cx="232" cy="22" rx="5" ry="3.8" fill="rgba(236,229,207,.22)"/></svg>')
if "TH_GC = " not in s:
    i = s.index("\n", s.index("C_KAPI = KC(")) + 1
    s = s[:i] + f"TH_GC = '''{TH_GC}'''\n" + 'C_GC = KC("gorunmez-canta.html", TH_GC, "Kendine iyi bak", "Görünmez Çanta: boyun, bel ve stres", "Stresin yükü boynunuzda mı, belinizde mi? Gerginlik haritası, 6 dakikalık sesli seans, her gün bir taş ve bir bilim kartı.")\n' + s[i:]
add_to_set("SELF_PAGES", "gorunmez-canta.html")
once('TOPICS = {\n', '    "gorunmez-canta.html": ("Kendine iyi bak", "Görünmez Çanta: boyun, bel ve stres"),\n')
add_to_list_after("SELF", "C_KNEE12", "C_GC")
m = re.search(r'\("Ağrıyla yaşamak", \[[^\]]*\]', s)
if '"gorunmez-canta.html"' not in m.group(0):
    blk = m.group(0).replace('["agriyi-anlamak.html"', '["gorunmez-canta.html", "agriyi-anlamak.html"', 1)
    assert blk != m.group(0)
    s = s[:m.start()] + blk + s[m.end():]
if '"gorunmez-canta.html"' not in s[s.index("PREM = {"):s.index("\n", s.index("PREM = {"))]:
    s = s.replace('PREM = {"dizin-12-sirri.html"', 'PREM = {"gorunmez-canta.html", "dizin-12-sirri.html"', 1)
if '"gorunmez-canta.html": "' not in s:
    once("PILL = {\n", '    "gorunmez-canta.html": "Görünmez Çanta",\n')

# ---------------------------------------------------------------- Stres, boyun ve bel ağrısı (cond74)
TH_SNB = ('<svg viewBox="0 0 320 150" aria-hidden="true"><path d="M60 140 H260" stroke="rgba(236,229,207,.3)" stroke-width="3" stroke-linecap="round"/>'
          '<circle cx="160" cy="28" r="12" fill="#8fa476"/>'
          '<path d="M160 42 C156 62 156 86 160 104 M160 104 L150 138 M160 104 L172 138 M159 56 L146 82 M159 56 L174 80" fill="none" stroke="#8fa476" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
          '<circle cx="160" cy="48" r="11" fill="none" stroke="#e2ab47" stroke-width="3"/><circle cx="159" cy="94" r="12" fill="none" stroke="#e2ab47" stroke-width="3"/>'
          '<path d="M90 70 q8 -10 16 0 t16 0 t16 0" fill="none" stroke="#8fb3c4" stroke-width="3" stroke-linecap="round"/>'
          '<path d="M198 70 q8 -10 16 0 t16 0 t16 0" fill="none" stroke="#8fb3c4" stroke-width="3" stroke-linecap="round"/></svg>')
if os.path.exists("cond74_part.py"):
    add_to_set("KOSE_PAGES", "stres-boyun-bel.html")
    once('TOPICS = {\n', '    "stres-boyun-bel.html": ("Hastalık rehberi", "Stres, boyun ve bel ağrısı"),\n')
    if "TH_SNB = " not in s:
        i = s.index("\n", s.index("C_TOR = KC(")) + 1
        s = s[:i] + f"TH_SNB = '''{TH_SNB}'''\n" + 'C_SNB = KC("stres-boyun-bel.html", TH_SNB, "Hastalık rehberi", "Stres, boyun ve bel ağrısı", "Stres boyna ve bele nasıl yansır? Ortak yol, boyun ve bel için ayrı ayrı araştırmalar, neyin işe yaradığı ve evde altı egzersiz.")\n' + s[i:]
    if "(C_SNB, " not in s:
        a = '(C_BACK, "bel"), '
        assert s.count(a) == 1
        s = s.replace(a, a + '(C_SNB, "bel boyun"), ', 1)
    if '"stres-boyun-bel.html": "' not in s:
        once("PILL = {\n", '    "stres-boyun-bel.html": "Stres, boyun ve bel",\n')

# ---------------------------------------------------------------- RELATED
RELATED_NEW = {
    "gorunmez-canta.html": ["stres-boyun-bel.html", "uc-kapi.html", "kas-gevsetme.html"],
    "stres-boyun-bel.html": ["gorunmez-canta.html", "boyun-agrisi.html", "bel-agrisi.html", "dis-sikma.html", "fibromiyalji.html"],
}
RELATED_ADD = [("stres.html", "gorunmez-canta.html"), ("boyun-agrisi.html", "stres-boyun-bel.html"), ("bel-agrisi.html", "stres-boyun-bel.html"),
               ("uc-kapi.html", "gorunmez-canta.html"), ("bas-agrisi.html", "stres-boyun-bel.html")]
for f, lst in RELATED_NEW.items():
    if f == "stres-boyun-bel.html" and not os.path.exists("cond74_part.py"):
        continue
    if f'    "{f}": [' not in s:
        once("RELATED = {\n", f'    "{f}": [' + ", ".join(f'"{x}"' for x in lst) + "],\n")
for f, x in RELATED_ADD:
    if x == "stres-boyun-bel.html" and not os.path.exists("cond74_part.py"):
        continue
    m = re.search(rf'^    "{re.escape(f)}": \[([^\]]*)\]', s, re.M)
    if m and f'"{x}"' not in m.group(1):
        s = s[:m.end() - 1] + f', "{x}"' + s[m.end() - 1:]

open(B, "w", encoding="utf-8").write(s)

M = "i18n_map.py"
t = open(M, encoding="utf-8").read()
for f, en in (("gorunmez-canta.html", "invisible-backpack.html"), ("stres-boyun-bel.html", "stress-neck-and-back-pain.html")):
    if f == "stres-boyun-bel.html" and not os.path.exists("cond74_part.py"):
        continue
    if f'"{f}":' not in t:
        a = '    "uc-kapi.html": "three-doors.html",\n'
        assert t.count(a) == 1
        t = t.replace(a, a + f'    "{f}": "{en}",\n', 1)
open(M, "w", encoding="utf-8").write(t)
print("reg_aralik tamam")
