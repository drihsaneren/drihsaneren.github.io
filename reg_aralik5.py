# -*- coding: utf-8 -*-
"""26 Aralık 2026 turu: Boyunda omurilik basısı (cond82, boyun), Ayak başparmağı kireçlenmesi (cond83, ayak), Düşük ayak (cond84, ayak),
Topuk kaldırma testi + Ev güvenliği listesi (self19) + 3 haber (IL_KOAX, IL_PREH, IL_CSF).
python3 reg_aralik5.py (idempotent; haber metni değişirse N1 de değişmeli)."""
import re
B = "build_pages.py"; s = open(B, encoding="utf-8").read()
def once(anchor, new, after=True):
    global s
    if new.strip() in s: return
    assert s.count(anchor) == 1, (s.count(anchor), anchor[:70])
    i = s.index(anchor) + (len(anchor) if after else 0); s = s[:i] + new + s[i:]
def add_set(name, item):
    global s
    m = re.search(rf'^{name} = \{{', s, re.M); e = s.index("}", m.start())
    if f'"{item}"' not in s[m.start():e]: s = s[:m.end()] + f'"{item}", ' + s[m.end():]
prev = "self18_part.py"
for p in ("cond82_part.py", "cond83_part.py", "cond84_part.py", "self19_part.py"):
    if f'"{p}"' not in s:
        assert s.count(f'"{prev}", ') == 1, prev; s = s.replace(f'"{prev}", ', f'"{prev}", "{p}", ')
    prev = p
def th(x): return '<svg viewBox="0 0 320 150" aria-hidden="true">' + x + '</svg>'
BODY = 'fill="none" stroke="#8fa476" stroke-linecap="round" stroke-linejoin="round"'
GOLD = 'fill="none" stroke="#e2ab47" stroke-linecap="round" stroke-linejoin="round"'
_vert = "".join(f'<rect x="112" y="{y}" width="44" height="17" rx="5" fill="#ece5cf" fill-opacity=".75"/><path d="M196 {y+3} h26 l8 6 l-8 6 h-26 z" fill="#ece5cf" fill-opacity=".45"/>' for y in (12, 36, 60, 84, 108))
TH = {
 "BO": th(_vert + '<path d="M176 4 V44 C176 54 180 58 182 66 C180 74 176 78 176 88 V146" fill="none" stroke="#8fa476" stroke-width="13" stroke-linecap="round"/><path d="M156 68 L172 68" stroke="#e2ab47" stroke-width="12" stroke-linecap="round"/><circle cx="176" cy="67" r="27" fill="none" stroke="#e2ab47" stroke-width="3" stroke-dasharray="6 5"/>'),
 "HR": th(f'<path d="M20 124 H300" stroke="#ece5cf" stroke-opacity=".3" stroke-width="4" stroke-linecap="round"/><path d="M96 14 V58 C96 76 78 88 78 104 C78 114 88 116 98 116 H262 C276 116 278 100 262 96 L232 92 C190 84 156 74 146 50 V14" {BODY} stroke-width="7"/><circle cx="226" cy="101" r="19" fill="rgba(226,171,71,.28)" stroke="#e2ab47" stroke-width="3"/><path d="M212 70 L206 58 M228 68 V54 M244 72 L252 60" {GOLD} stroke-width="4"/>'),
 "DZ": th(f'<path d="M30 132 H290" stroke="#ece5cf" stroke-opacity=".35" stroke-width="4" stroke-linecap="round"/><path d="M112 10 L176 40 L168 96" {BODY} stroke-width="13"/><path d="M168 96 L206 126" {BODY} stroke-width="13"/><path d="M168 96 L222 92" {GOLD} stroke-width="5" stroke-dasharray="8 7"/><path d="M226 122 C240 114 242 104 236 94 M236 94 L228 100 M236 94 L243 102" {GOLD} stroke-width="4"/>'),
 "TK": th(f'<path d="M50 130 H270" stroke="#ece5cf" stroke-opacity=".35" stroke-width="4" stroke-linecap="round"/><path d="M118 8 C108 34 112 54 128 74 L124 92 L170 124 H194" {BODY} stroke-width="9"/><path d="M154 8 C156 36 152 56 146 74 C158 92 172 104 190 112" {BODY} stroke-width="9"/><path d="M112 22 C106 38 110 52 120 64" {GOLD} stroke-width="5"/><path d="M88 122 V92 M80 101 L88 92 L96 101" {GOLD} stroke-width="5"/><g fill="#e2ab47"><circle cx="222" cy="40" r="6"/><circle cx="242" cy="40" r="6"/><circle cx="262" cy="40" r="6"/></g><circle cx="282" cy="40" r="6" fill="#ece5cf" fill-opacity=".3"/>'),
 "EG": th(f'<path d="M86 72 L160 16 L234 72 M102 62 V134 H218 V62" {BODY} stroke-width="8"/><path d="M124 78 l7 7 l13 -14 M124 106 l7 7 l13 -14" {GOLD} stroke-width="5"/><path d="M158 80 H198 M158 108 H190" stroke="#ece5cf" stroke-opacity=".75" stroke-width="6" stroke-linecap="round"/>'),
}
CARDS = [
 ("C_BO", "BO", "C_SNB = KC(", "boyunda-omurilik-basisi.html", "Hastalık rehberi", "Boyunda omurilik basısı", "Ellerde beceriksizlik ve yürürken dengesizlik bir aradaysa: neyle karışır, tanı nasıl konur, ne zaman acildir?"),
 ("C_HR", "HR", "C_SNB = KC(", "ayak-basparmagi-kireclenmesi.html", "Hastalık rehberi", "Ayak başparmağı kireçlenmesi", "Adım iterken başparmak kökünde ağrı ve tutukluk (halluks rijidus): ayakkabı seçimi, guttan farkı ve dört egzersiz."),
 ("C_DZ", "DZ", "C_SNB = KC(", "dusuk-ayak.html", "Hastalık rehberi", "Düşük ayak", "Ayak ucunuz yere mi takılıyor? Nedenleri, ortez, takılıp düşmeyi önleme ve dört egzersiz."),
 ("C_TK", "TK", "C_GC = KC(", "topuk-kaldirma-testi.html", "Kendine iyi bak", "Topuk kaldırma testi", "Tek ayak ucunda kaç kez yükselebiliyorsunuz? Tempolu sayaç saysın, iki bacağınızı karşılaştırın."),
 ("C_EG", "EG", "C_GC = KC(", "ev-guvenligi.html", "Kendine iyi bak", "Ev güvenliği listesi", "Düşmeye karşı 16 soru: evi oda oda dolaşın, yapılacaklar listeniz çıksın, yakınınıza gönderin."),
]
for c, k, a, href, kind, title, text in CARDS:
    if f"{c} = KC(" not in s:
        i = s.index("\n", s.index(a)) + 1
        s = s[:i] + f"TH_{k} = '''{TH[k]}'''\n{c} = KC(\"{href}\", TH_{k}, \"{kind}\", \"{title}\", \"{text}\")\n" + s[i:]
    once("TOPICS = {\n", f'    "{href}": ("{kind}", "{title}"),\n')
    add_set("SELF_PAGES" if kind == "Kendine iyi bak" else "KOSE_PAGES", href)
for a, b in (('(C_HERNIA, "boyun"), ', '(C_BO, "boyun"), '), ('(C_HV, "ayak"), ', '(C_HR, "ayak"), '), ('(C_TTS, "ayak"), ', '(C_DZ, "ayak"), ')):
    if b not in s: once(a, b)
if "C_TK," not in s:
    assert s.count("C_GC, C_KT, ") == 1; s = s.replace("C_GC, C_KT, ", "C_GC, C_EG, C_TK, C_KT, ")
if '["topuk-kaldirma-testi.html"' not in s:
    s = s.replace('("Kendinizi ölçün", ["konusma-testi.html"', '("Kendinizi ölçün", ["topuk-kaldirma-testi.html", "konusma-testi.html"', 1)
    s = s.replace('("Günlük hayat için", ["uzun-yolculuk.html"', '("Günlük hayat için", ["ev-guvenligi.html", "uzun-yolculuk.html"', 1)
for h, n in (("boyunda-omurilik-basisi.html", "Omurilik basısı"), ("ayak-basparmagi-kireclenmesi.html", "Başparmak kireçlenmesi"), ("dusuk-ayak.html", "Düşük ayak"), ("topuk-kaldirma-testi.html", "Topuk kaldırma testi"), ("ev-guvenligi.html", "Ev güvenliği listesi")):
    once("PILL = {\n", f'    "{h}": "{n}",\n')
REL = {"boyunda-omurilik-basisi.html": ["boyun-fitigi.html", "karpal-tunel-sendromu.html", "omurilik-yaralanmasi.html", "ev-guvenligi.html"],
 "ayak-basparmagi-kireclenmesi.html": ["halluks-valgus.html", "morton-noromasi.html", "romatoid-artrit.html"],
 "dusuk-ayak.html": ["bel-fitigi.html", "diyabetik-noropati.html", "inme-rehabilitasyonu.html", "ev-guvenligi.html"],
 "topuk-kaldirma-testi.html": ["asil-tendinopatisi.html", "sandalye-testi.html", "denge-testi.html"],
 "ev-guvenligi.html": ["dusme-onleme.html", "dusme-riski-testi.html", "dustukten-sonra-kalkma.html"]}
for f, l in REL.items():
    if f'    "{f}": [' not in s: once("RELATED = {\n", f'    "{f}": [' + ", ".join(f'"{x}"' for x in l) + "],\n")
for f, x in (("boyun-fitigi.html", "boyunda-omurilik-basisi.html"), ("karpal-tunel-sendromu.html", "boyunda-omurilik-basisi.html"), ("halluks-valgus.html", "ayak-basparmagi-kireclenmesi.html"), ("bel-fitigi.html", "dusuk-ayak.html"), ("diyabetik-noropati.html", "dusuk-ayak.html"), ("asil-tendinopatisi.html", "topuk-kaldirma-testi.html"), ("sandalye-testi.html", "topuk-kaldirma-testi.html"), ("dusme-onleme.html", "ev-guvenligi.html"), ("dusme-riski-testi.html", "ev-guvenligi.html")):
    m = re.search(rf'^    "{re.escape(f)}": \[([^\]]*)\]', s, re.M); assert m, f
    if f'"{x}"' not in m.group(1): s = s[:m.end() - 1] + f', "{x}"' + s[m.end() - 1:]

IL = """IL_KOAX = '''<svg viewBox="0 0 320 180" aria-hidden="true"><rect width="320" height="180" fill="#223020"/>
<path d="M108 14 L126 78 M150 14 L150 74 M126 106 L112 168 M156 106 L154 168" fill="none" stroke="#8fa476" stroke-width="8" stroke-linecap="round"/>
<path d="M118 78 C128 90 150 90 160 76 M120 104 C132 96 150 96 160 106" fill="none" stroke="#ece5cf" stroke-opacity=".8" stroke-width="6" stroke-linecap="round"/>
<circle cx="139" cy="92" r="33" fill="rgba(226,171,71,.16)" stroke="#e2ab47" stroke-width="3" stroke-dasharray="6 5"/>
<g fill="#d8b25e"><rect x="212" y="112" width="16" height="38" rx="4"/><rect x="238" y="84" width="16" height="66" rx="4"/><rect x="264" y="60" width="16" height="90" rx="4"/></g></svg>'''
IL_PREH = '''<svg viewBox="0 0 320 180" aria-hidden="true"><rect width="320" height="180" fill="#223020"/>
<path d="M30 156 H290" stroke="rgba(236,229,207,.3)" stroke-width="4" stroke-linecap="round"/>
<circle cx="96" cy="38" r="13" fill="#8fa476"/><path d="M94 54 L88 100 M92 64 L70 84 M92 64 L114 80 L128 72 M88 100 L72 126 L56 152 M88 100 L108 124 L106 152" fill="none" stroke="#8fa476" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M144 104 H176 M166 94 L176 104 L166 114" fill="none" stroke="#e2ab47" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M200 156 V72 H276 V156" fill="none" stroke="#ece5cf" stroke-opacity=".75" stroke-width="6" stroke-linejoin="round"/><path d="M238 84 V112 M224 98 H252" stroke="#e2ab47" stroke-width="7" stroke-linecap="round"/><path d="M228 156 V132 H248 V156" fill="none" stroke="#ece5cf" stroke-opacity=".75" stroke-width="5"/></svg>'''
IL_CSF = '''<svg viewBox="0 0 320 180" aria-hidden="true"><rect width="320" height="180" fill="#223020"/>
<path d="M92 118 C62 112 58 78 82 68 C82 42 118 32 136 48 C156 32 192 44 192 68 C214 78 212 110 188 116 C178 136 150 140 138 126 C122 140 98 136 92 118 Z" fill="none" stroke="#8fa476" stroke-width="6" stroke-linejoin="round"/>
<path d="M86 90 C98 72 110 108 122 90 S146 72 158 90 S182 108 194 90" fill="none" stroke="#7fb3c8" stroke-width="6" stroke-linecap="round"/>
<path d="M98 152 C108 144 118 160 128 152 S148 144 158 152 S178 160 188 152" fill="none" stroke="#7fb3c8" stroke-opacity=".5" stroke-width="4" stroke-linecap="round"/>
<path d="M256 34 A26 26 0 1 0 276 76 A22 22 0 0 1 256 34 Z" fill="#d8b25e"/></svg>'''
"""
if "IL_KOAX = " not in s: once("NEWS = [\n", IL, after=False)
N1 = ''' dict(il=IL_KOAX, g="hareket", cat="Diz kireçlenmesi", date="Aralık 2026",
      title="Diz kireçlenmesinde 72 çalışma: egzersiz işlevi artırabilir, türü belirgin fark yaratmıyor",
      text="18 Aralık 2026'da Frontiers in Physiology'de yayımlanan derleme, diz kireçlenmesinde egzersizi inceleyen 72 randomize çalışmayı (5.056 kişi) birleştirdi. Egzersiz yapanlar hem kendi bildirdikleri günlük işlevde hem de yürüme ve sandalyeden kalkma gibi ölçülen testlerde ortalama olarak daha iyi sonuç aldı. Egzersizin türü sonucu anlamlı biçimde değiştirmedi. Kişilerin kendi bildirdiği işlevde kazanç gözetimli programlarda görüldü; gözetimsiz programlarda ortalama etki sıfıra yakındı.",
      point="Araştırmacılar kanıtın kesinliğini bildirilen işlev için düşük, ölçülen testler için çok düşük buldu; 72 çalışmanın yalnızca 6'sında yanlılık riski düşüktü ve sonuçlar çalışmadan çalışmaya çok değişti. Haftalık doz için verilen değer de keşif amaçlı, bir reçete değil. Aynı ay Osteoarthritis and Cartilage'da çıkan yıllık değerlendirme de belirli bir doz ya da türün tutarlı üstünlüğünü bulmadı. Yani sürdürebileceğiniz egzersizi seçmek makul bir başlangıç; bir fizyoterapistle başlamak yardımcı olabilir.",
      src=[("Frontiers in Physiology, 18 Aralık 2026", "https://www.frontiersin.org/journals/physiology/articles/10.3389/fphys.2026.2019497/full"), ("Osteoarthritis and Cartilage, 4 Aralık 2026", "https://pubmed.ncbi.nlm.nih.gov/43139199/")],
      rel=("Diz kireçlenmesi rehberi", "diz-kireclenmesi.html")),
 dict(il=IL_PREH, g="hareket", cat="Ameliyata hazırlık", date="Aralık 2026",
      title="Ameliyattan önce egzersiz: 96 çalışmaya göre hastanede kalış kısalabilir",
      text="British Journal of Anaesthesia'nın Aralık 2026 sayısındaki derleme, ameliyat öncesi egzersiz programlarını karşılaştırdı: 96 randomize çalışma, 7.396 kişi, ortanca yaş 66; çalışmaların yaklaşık %41'i ortopedik ameliyatlarla ilgiliydi. Dayanıklılık, solunum ve günlük işlev egzersizlerini birleştiren programlar, olağan bakıma göre hastanede kalışı ortalama 3,4 gün kısalttı (orta düzeyde kanıt). Aynı birleşim daha az ameliyat sonrası sorunla da ilişkiliydi, ama bu sonucun kesinliği çok düşük. Dayanıklılık ve güç egzersizi birlikte yaşam kalitesini artırabilir.",
      point="Hiçbir egzersiz türü ameliyattan sonraki bedensel toparlanmayı anlamlı biçimde iyileştirmedi. 96 çalışmanın 74'ünde yanlılık riski yüksekti; tek başına solunum egzersizinin kalış süresine etkisi, uç değerli üç çalışma çıkarılınca anlamlılığını yitirdi. Ameliyatınız planlandıysa hangi egzersizin size uygun olduğunu cerrahınıza ve anestezi hekiminize sorun; bu yüzden ameliyatınızı ertelemeyin.",
      src=[("British Journal of Anaesthesia, Aralık 2026 (tam metin)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13814853/")],
      rel=("Protez sonrası rehabilitasyon rehberi", "protez-sonrasi.html")),
 dict(il=IL_CSF, g="beyin", cat="Uyku ve beyin", date="Kasım 2026",
      title="Uykuda beyni yıkayan sıvı dalgaları yaşla zayıflıyor",
      text="Beyni çevreleyen sıvı, derin uykuda yavaş dalgalar hâlinde akar; bu akışın atıkların uzaklaştırılmasına yardım ettiği düşünülüyor. ABD'de MIT öncülüğünde yapılan ve 13 Kasım 2026'da Nature Aging'de yayımlanan çalışmada 18–39 ve 60–84 yaş arası toplam 72 sağlıklı kişi gece MR cihazında uyurken izlendi. Uykudaki sıvı dalgaları ileri yaştakilerde belirgin biçimde daha küçüktü. Bu azalma, derin uykuya özgü yavaş beyin dalgalarının zayıflamasıyla ve damarların beyin etkinliğine daha az yanıt vermesiyle ilişkiliydi.",
      point="Çalışma bir anlık görüntü sunuyor: atık temizliğini doğrudan ölçmedi ve bu değişimin bunamaya yol açtığını göstermiyor; katılımcıların hiçbirinde böyle bir hastalık yoktu. İleri yaştaki bazı kişilerin dalgaları gençlerinki kadar güçlüydü, nedeni henüz bilinmiyor. İleri yaşta bu akışı artırdığı gösterilmiş bir yöntem de yok. Uykunuz uzun süredir bozuksa, horlama ve nefes durması varsa hekiminize danışın.",
      src=[("Nature Aging, 13 Kasım 2026", "https://www.nature.com/articles/s43587-026-01270-4"), ("MIT / EurekAlert, 13 Kasım 2026", "https://www.eurekalert.org/news-releases/1151756")],
      rel=("İyi uyku için", "uyku.html")),
'''
if 'dict(il=IL_KOAX,' not in s: once(' dict(il=IL_FRAIL, g="hareket"', N1, after=False)
open(B, "w", encoding="utf-8").write(s)

M = "i18n_map.py"; t = open(M, encoding="utf-8").read()
for f, en in (("boyunda-omurilik-basisi.html", "degenerative-cervical-myelopathy.html"), ("ayak-basparmagi-kireclenmesi.html", "hallux-rigidus.html"), ("dusuk-ayak.html", "foot-drop.html"), ("topuk-kaldirma-testi.html", "heel-raise-test.html"), ("ev-guvenligi.html", "home-safety-checklist.html")):
    if f'"{f}":' not in t:
        a = '    "uc-kapi.html": "three-doors.html",\n'; assert t.count(a) == 1; t = t.replace(a, a + f'    "{f}": "{en}",\n')
open(M, "w", encoding="utf-8").write(t)
print("reg_aralik5 tamam")
