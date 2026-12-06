# -*- coding: utf-8 -*-
"""6 Aralık 2026 turu: Kas düğümleri ve miyofasiyal ağrı (cond75, Hastalık rehberi, bölge: genel),
Kışın güvenle hareket (self16, Kendine iyi bak). Ağrı ağacına üç bölge agac_part.py'de doğrudan eklendi;
bu betik miyofasiyal rehberini bel ve boyun ağaçlarına çapraz bağlantı olarak ekler.
Kullanım: python3 reg_aralik2.py  (tekrar çalıştırılırsa eklenenleri atlar)."""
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


# ---------------------------------------------------------------- exec listesi
prev = "agac_part.py"
for part in ("cond75_part.py", "self16_part.py"):
    if os.path.exists(part) and f'"{part}"' not in s:
        once(f'"{prev}", ', f'"{part}", ')
    if f'"{part}"' in s:
        prev = part

# ---------------------------------------------------------------- Miyofasiyal ağrı (cond75)
TH_MY = ('<svg viewBox="0 0 320 150" aria-hidden="true"><path d="M60 140 H260" stroke="rgba(236,229,207,.3)" stroke-width="3" stroke-linecap="round"/>'
         '<circle cx="160" cy="26" r="12" fill="#8fa476"/>'
         '<path d="M160 40 V104 M160 104 L150 138 M160 104 L170 138 M160 52 C146 54 132 58 124 66 L118 92 M160 52 C174 54 188 58 196 66 L202 92" fill="none" stroke="#8fa476" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
         '<circle cx="142" cy="54" r="5" fill="#d8b25e"/><circle cx="178" cy="54" r="5" fill="#d8b25e"/><circle cx="150" cy="74" r="4" fill="#d8b25e"/><circle cx="170" cy="74" r="4" fill="#d8b25e"/>'
         '<circle cx="142" cy="54" r="13" fill="none" stroke="#e2ab47" stroke-width="2.5" stroke-dasharray="3 4"/><circle cx="178" cy="54" r="13" fill="none" stroke="#e2ab47" stroke-width="2.5" stroke-dasharray="3 4"/></svg>')
if os.path.exists("cond75_part.py"):
    add_to_set("KOSE_PAGES", "miyofasiyal-agri.html")
    once('TOPICS = {\n', '    "miyofasiyal-agri.html": ("Hastalık rehberi", "Kas düğümleri ve miyofasiyal ağrı"),\n')
    if "TH_MY = " not in s:
        i = s.index("\n", s.index("C_SNB = KC(")) + 1
        s = s[:i] + f"TH_MY = '''{TH_MY}'''\n" + 'C_MY = KC("miyofasiyal-agri.html", TH_MY, "Hastalık rehberi", "Kas düğümleri ve miyofasiyal ağrı", "Ensede, omuzda ya da sırtta bastırınca ağrıyan sert noktalar: ne oldukları, bilimin neyi tartıştığı, neyin işe yaradığı ve evde altı egzersiz.")\n' + s[i:]
    if "(C_MY, " not in s:
        a = '(C_FIBRO, "genel"), '
        assert s.count(a) == 1
        s = s.replace(a, a + '(C_MY, "genel"), ', 1)
    if '"miyofasiyal-agri.html": "' not in s:
        once("PILL = {\n", '    "miyofasiyal-agri.html": "Kas düğümleri",\n')

# ---------------------------------------------------------------- Kışın güvenle hareket (self16)
TH_KIS = ('<svg viewBox="0 0 320 150" aria-hidden="true"><path d="M60 140 H260" stroke="#8fb3c4" stroke-width="3" stroke-linecap="round"/>'
          '<circle cx="160" cy="30" r="12" fill="#8fa476"/>'
          '<path d="M160 44 V100 M160 58 L134 72 L120 70 M160 58 L186 72 L200 70 M160 100 L148 120 L146 138 M160 100 L172 120 L174 138 M146 138 L134 136 M174 138 L186 136" fill="none" stroke="#8fa476" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
          '<g fill="#ece5cf" opacity=".55"><circle cx="96" cy="34" r="3"/><circle cx="226" cy="22" r="3.5"/><circle cx="240" cy="62" r="2.5"/><circle cx="84" cy="82" r="2.5"/><circle cx="110" cy="112" r="2"/><circle cx="214" cy="104" r="2"/></g>'
          '<path d="M226 22 v-7 M226 22 v7 M226 22 h-7 M226 22 h7" stroke="#ece5cf" stroke-width="1.6" stroke-linecap="round" opacity=".6"/></svg>')
if os.path.exists("self16_part.py"):
    add_to_set("SELF_PAGES", "kisin-hareket.html")
    once('TOPICS = {\n', '    "kisin-hareket.html": ("Kendine iyi bak", "Kışın güvenle hareket"),\n')
    if "TH_KIS = " not in s:
        i = s.index("\n", s.index("C_GC = KC(")) + 1
        s = s[:i] + f"TH_KIS = '''{TH_KIS}'''\n" + 'C_KIS = KC("kisin-hareket.html", TH_KIS, "Kendine iyi bak", "Kışın güvenle hareket", "Buzda penguen gibi yürümek, kar kürerken kalbi korumak ve soğukta güvenle egzersiz; bugün ne yapacağınıza göre hazırlık listesi.")\n' + s[i:]
    add_to_list_after("SELF", "C_GC", "C_KIS")
    m = re.search(r'\("Günlük hayat için", \[[^\]]*\]', s)
    if '"kisin-hareket.html"' not in m.group(0):
        blk = m.group(0).replace('["dustukten-sonra-kalkma.html"', '["kisin-hareket.html", "dustukten-sonra-kalkma.html"', 1)
        assert blk != m.group(0)
        s = s[:m.start()] + blk + s[m.end():]
    if '"kisin-hareket.html": "' not in s:
        once("PILL = {\n", '    "kisin-hareket.html": "Kışın hareket",\n')

# ---------------------------------------------------------------- RELATED
RELATED_NEW = {
    "miyofasiyal-agri.html": ["stres-boyun-bel.html", "boyun-agrisi.html", "fibromiyalji.html", "dis-sikma.html", "gorunmez-canta.html"],
    "kisin-hareket.html": ["dusme-onleme.html", "dustukten-sonra-kalkma.html", "surekli-usume.html", "guc-devresi.html"],
}
RELATED_ADD = [("boyun-agrisi.html", "miyofasiyal-agri.html"), ("stres-boyun-bel.html", "miyofasiyal-agri.html"), ("fibromiyalji.html", "miyofasiyal-agri.html"),
               ("dusme-onleme.html", "kisin-hareket.html"), ("surekli-usume.html", "kisin-hareket.html")]
for f, lst in RELATED_NEW.items():
    if f'    "{f}": [' not in s:
        once("RELATED = {\n", f'    "{f}": [' + ", ".join(f'"{x}"' for x in lst) + "],\n")
for f, x in RELATED_ADD:
    m = re.search(rf'^    "{re.escape(f)}": \[([^\]]*)\]', s, re.M)
    if m and f'"{x}"' not in m.group(1):
        s = s[:m.end() - 1] + f', "{x}"' + s[m.end() - 1:]

open(B, "w", encoding="utf-8").write(s)

# ---------------------------------------------------------------- İngilizce adresler
M = "i18n_map.py"
t = open(M, encoding="utf-8").read()
for f, en in (("miyofasiyal-agri.html", "myofascial-pain.html"), ("kisin-hareket.html", "moving-safely-in-winter.html")):
    if f'"{f}":' not in t:
        a = '    "uc-kapi.html": "three-doors.html",\n'
        assert t.count(a) == 1
        t = t.replace(a, a + f'    "{f}": "{en}",\n', 1)
open(M, "w", encoding="utf-8").write(t)

# ---------------------------------------------------------------- Ağrı ağacı: miyofasiyal rehberine çapraz bağlantı (bel: sırt dalı, boyun: kas dalı)
G = "agac_part.py"
g = open(G, encoding="utf-8").read()
LEAF = '("miyofasiyal-agri.html", "Kas düğümleri ve miyofasiyal ağrı", "Kas ağrısı")'
if LEAF not in g:
    for a in ('("kaburga-kirigi.html", "Kaburga kırığı ve morarması")]', '("boyun-duzlesmesi.html", "Boyun düzleşmesi")]'):
        assert g.count(a) == 1, a
        g = g.replace(a, a[:-1] + ", " + LEAF + "]", 1)
open(G, "w", encoding="utf-8").write(g)
print("reg_aralik2 tamam")
