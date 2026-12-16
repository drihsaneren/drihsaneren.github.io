# -*- coding: utf-8 -*-
"""16 Aralık 2026 turu: Meralgia parestetika (cond80, diz), Kompleks bölgesel ağrı sendromu (cond81, genel), Konuşma testi (self18) + 3 haber.
python3 reg_aralik4.py (idempotent; haber metni değişirse CARD da değişmeli)."""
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
for p, prev in (("cond80_part.py", "self17_part.py"), ("cond81_part.py", "cond80_part.py"), ("self18_part.py", "cond81_part.py")):
    if f'"{p}"' not in s: once(f'"{prev}", ', f'"{p}", ')
def th(x): return '<svg viewBox="0 0 320 150" aria-hidden="true">' + x + '</svg>'
BODY = 'fill="none" stroke="#8fa476" stroke-linecap="round" stroke-linejoin="round"'
TH = {
 "MP": th(f'<path d="M104 10 C100 34 100 50 108 66 L118 144 M216 10 C222 34 222 50 214 66 L204 144 M160 62 L156 144 M160 62 L164 144" {BODY} stroke-width="7"/><path d="M98 26 H222" stroke="#ece5cf" stroke-opacity=".7" stroke-width="8" stroke-linecap="round"/><path d="M196 18 C204 46 206 70 202 104" fill="none" stroke="#e2ab47" stroke-width="3" stroke-dasharray="6 5"/><ellipse cx="198" cy="88" rx="12" ry="30" fill="rgba(226,171,71,.28)" stroke="#e2ab47" stroke-width="3"/>'),
 "KA": th(f'<path d="M46 96 H140 C160 96 168 84 186 80 L232 70 M140 96 L244 92 M142 102 L240 110 M140 108 L222 126 M150 88 L176 56 M46 122 H132" {BODY} stroke-width="8"/><g fill="none" stroke="#e2ab47" stroke-width="3" stroke-linecap="round"><path d="M196 38 C188 28 204 22 196 12"/><path d="M218 40 C210 30 226 24 218 14"/><path d="M240 42 C232 32 248 26 240 16"/></g><circle cx="196" cy="94" r="30" fill="rgba(226,171,71,.2)" stroke="#e2ab47" stroke-width="3" stroke-dasharray="5 5"/>'),
 "KT": th(f'<circle cx="104" cy="32" r="13" fill="#8fa476"/><path d="M104 48 L100 92 M103 58 L82 76 L72 66 M103 58 L122 76 L136 70 M100 92 L82 114 L64 130 M100 92 L120 112 L122 138" {BODY} stroke-width="8"/><path d="M150 20 H262 A12 12 0 0 1 274 32 V62 A12 12 0 0 1 262 74 H176 L156 88 L160 74 H150 A12 12 0 0 1 138 62 V32 A12 12 0 0 1 150 20 Z" fill="rgba(226,171,71,.14)" stroke="#e2ab47" stroke-width="3" stroke-linejoin="round"/><path d="M160 40 H250 M160 56 H222" stroke="#ece5cf" stroke-opacity=".75" stroke-width="5" stroke-linecap="round"/>'),
}
CARDS = [
 ("C_MP", "TH_MP", "MP", "C_SNB = KC(", "uylukta-uyusma.html", "Hastalık rehberi", "Uylukta uyuşma ve yanma (meralgia parestetika)", "Uyluğun dış yanında yanma ve uyuşma: sıkı kemerden gebeliğe nedenleri, bel fıtığından farkı ve dört egzersiz."),
 ("C_KA", "TH_KA", "KA", "C_SNB = KC(", "kompleks-bolgesel-agri-sendromu.html", "Hastalık rehberi", "Kompleks bölgesel ağrı sendromu", "Kırık ya da ameliyattan sonra geçmeyen yanıcı ağrı, renk ve ısı değişikliği: nasıl tanınır, neden erken ve nazik hareket gerekir?"),
 ("C_KT", "TH_KT", "KT", "C_GC = KC(", "konusma-testi.html", "Kendine iyi bak", "Konuşma testi: temponuz yeterli mi?", "Cihaz gerekmez: yürürken konuşabiliyor, şarkı söyleyebiliyor musunuz? Temponuzu ve haftalık hedefe katkısını görün."),
]
for c, t, k, a, href, kind, title, text in CARDS:
    if f"{c} = KC(" not in s:
        i = s.index("\n", s.index(a)) + 1
        s = s[:i] + f"{t} = '''{TH[k]}'''\n{c} = KC(\"{href}\", {t}, \"{kind}\", \"{title}\", \"{text}\")\n" + s[i:]
    once("TOPICS = {\n", f'    "{href}": ("{kind}", "{title}"),\n')
    add_set("SELF_PAGES" if c == "C_KT" else "KOSE_PAGES", href)
for a, b in (('(C_GTPS, "diz")', ', (C_MP, "diz")'), ('(C_FIBRO, "genel"), ', '(C_KA, "genel"), ')):
    if b.strip(", ") not in s: once(a, b)
if "C_KT," not in s:
    assert s.count("C_GC, C_YOL, ") == 1; s = s.replace("C_GC, C_YOL, ", "C_GC, C_KT, C_YOL, ")
s = s.replace('("Kendinizi ölçün", ["otur-kalk-testi.html"', '("Kendinizi ölçün", ["konusma-testi.html", "otur-kalk-testi.html"', 1)
for h, n in (("uylukta-uyusma.html", "Uylukta uyuşma"), ("kompleks-bolgesel-agri-sendromu.html", "Kompleks bölgesel ağrı"), ("konusma-testi.html", "Konuşma testi")):
    once("PILL = {\n", f'    "{h}": "{n}",\n')
REL = {"uylukta-uyusma.html": ["bel-fitigi.html", "kalca-yan-agrisi.html", "kalca-kireclenmesi.html", "gebelikte-bel-agrisi.html"],
 "kompleks-bolgesel-agri-sendromu.html": ["el-bilegi-kirigi.html", "agriyi-anlamak.html", "ayak-bilegi-kirigi.html"],
 "konusma-testi.html": ["tempolu-yuruyus.html", "nabiz-olcer.html", "hareket.html"]}
for f, l in REL.items():
    if f'    "{f}": [' not in s: once("RELATED = {\n", f'    "{f}": [' + ", ".join(f'"{x}"' for x in l) + "],\n")
for f, x in (("kalca-yan-agrisi.html", "uylukta-uyusma.html"), ("bel-fitigi.html", "uylukta-uyusma.html"), ("el-bilegi-kirigi.html", "kompleks-bolgesel-agri-sendromu.html"), ("nabiz-olcer.html", "konusma-testi.html"), ("tempolu-yuruyus.html", "konusma-testi.html")):
    m = re.search(rf'^    "{re.escape(f)}": \[([^\]]*)\]', s, re.M); assert m, f
    if f'"{x}"' not in m.group(1): s = s[:m.end() - 1] + f', "{x}"' + s[m.end() - 1:]

IL = """IL_FRAIL = '''<svg viewBox="0 0 320 180" aria-hidden="true"><rect width="320" height="180" fill="#223020"/>
<path d="M40 156 H280" stroke="rgba(236,229,207,.3)" stroke-width="4" stroke-linecap="round"/>
<path d="M92 98 H148 M98 98 V156 M142 98 V156 M92 98 V56" fill="none" stroke="rgba(236,229,207,.5)" stroke-width="6" stroke-linecap="round"/>
<circle cx="122" cy="38" r="13" fill="#8fa476"/><path d="M120 54 L114 94 H156 L160 154" fill="none" stroke="#8fa476" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M120 64 L146 78 L166 58" fill="none" stroke="#8fa476" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M152 56 H182 M152 48 V64 M182 48 V64" stroke="#e2ab47" stroke-width="7" stroke-linecap="round"/>
<g fill="#d8b25e"><rect x="214" y="116" width="14" height="40" rx="4"/><rect x="236" y="98" width="14" height="58" rx="4"/><rect x="258" y="84" width="14" height="72" rx="4"/></g></svg>'''
IL_EDAR = '''<svg viewBox="0 0 320 180" aria-hidden="true"><rect width="320" height="180" fill="#223020"/>
<path d="M66 108 C44 104 40 74 60 64 C60 40 92 28 108 42 C126 26 158 36 160 58 C180 66 180 98 160 104 C154 126 126 132 112 118 C98 130 72 126 66 108 Z" fill="none" stroke="#8fa476" stroke-width="6" stroke-linejoin="round"/>
<path d="M110 44 V116 M78 72 C88 66 96 74 94 84 M142 66 C130 64 126 76 130 86" fill="none" stroke="#8fa476" stroke-width="4" stroke-linecap="round"/>
<circle cx="142" cy="96" r="15" fill="rgba(201,107,90,.35)" stroke="#c96b5a" stroke-width="3"/>
<g transform="rotate(-28 236 92)"><rect x="196" y="74" width="80" height="36" rx="18" fill="#ece5cf"/><path d="M236 74 H258 A18 18 0 0 1 258 110 H236 Z" fill="#e2ab47"/></g></svg>'''
IL_PONS = '''<svg viewBox="0 0 320 180" aria-hidden="true"><rect width="320" height="180" fill="#223020"/>
<path d="M112 160 V134 C86 126 72 104 74 78 C76 44 104 24 134 26 C162 28 180 48 180 72 L192 92 L180 98 V112 C180 124 170 128 156 126" fill="none" stroke="#8fa476" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M150 108 H186" stroke="#c98a7a" stroke-width="9" stroke-linecap="round"/><path d="M162 102 H214 C232 102 232 124 250 124" fill="none" stroke="#e2ab47" stroke-width="5" stroke-linecap="round"/>
<rect x="246" y="112" width="34" height="26" rx="7" fill="#d8b25e"/>
<path d="M150 98 C136 90 130 78 132 64 M140 106 C120 98 112 80 114 60" fill="none" stroke="#e2ab47" stroke-width="3" stroke-dasharray="5 5" stroke-linecap="round"/></svg>'''
"""
if "IL_FRAIL = " not in s: once("NEWS = [\n", IL, after=False)
N1 = ''' dict(il=IL_FRAIL, g="hareket", cat="Kas gücü", date="Aralık 2026",
      title="Kırılgan yaşlılarda 97 çalışma: egzersiz işe yarayabilir, en iyi türü ise belli değil",
      text="14 Aralık 2026'da Frontiers in Public Health'te yayımlanan derleme, kırılgan ya da kırılganlık sınırındaki yaşlılarla kas kaybı (sarkopeni) olanlarda egzersiz türlerini karşılaştırdı: 97 randomize çalışma, 9.665 kişi, yaş ortalaması yaklaşık 76. Güç egzersizi, güç, denge, dayanıklılık ve esneklikten en az ikisini birleştiren karma programlar ve tai chi gibi zihin-beden egzersizleri, egzersiz yapmayan ya da olağan bakım alan gruplara göre el kavrama gücünü yaklaşık 2,4–3,5 kg artırmış görünüyor. Karma programlar ve güç egzersizi sandalyeden kalkma ve kalk-yürü testlerinde de daha iyi sonuçlarla ilişkiliydi; yürüme hızı için kanıt belirsiz.",
      point="Araştırmacılara göre sonuçların çoğuna güven düşük ya da çok düşük ve türler arasındaki fark belirsiz. Kavrama gücündeki artış, belirgin sayılan 5 kg sınırının altında kaldı; denge testinde anlamlı fark bulunmadı. Programların çoğu kısaydı (ortanca 12 hafta); düşme, hastaneye yatış ve yan etkiler değerlendirilmedi. Yani “tek doğru egzersiz” yok; güvenle sürdürebileceğiniz programı hekiminiz ve fizyoterapistinizle seçebilirsiniz.",
      src=[("Frontiers in Public Health, 14 Aralık 2026", "https://www.frontiersin.org/journals/public-health/articles/10.3389/fpubh.2026.2026676/full"), ("Bioengineer.org, 14 Aralık 2026", "https://bioengineer.org/exercise-may-improve-strength-for-older-adults-with-frailty-or-sarcopenia/")],
      rel=("Sarkopeni rehberi", "sarkopeni.html")),
'''
N2 = ''' dict(il=IL_EDAR, g="beyin", cat="İnme", date="Eylül 2026",
      title="İnmeden sonraki ilk 24 saatte başlanan bir hap, Çin'deki çalışmada iyileşmeyi artırdı",
      text="Çin'de 40 merkezde yürütülen ERASE-STROKE çalışmasında, damar tıkanmasına bağlı, beynin ön dolaşımında engellilik yaratan bir inme geçiren 614 kişiye ilk 24 saat içinde edaravon hapı ya da plasebo başlandı ve tedavi 28 gün sürdü. 90. günde hiç belirtisi kalmayan ya da günlük yaşamını belirgin biçimde etkilemeyen belirtileri olanların oranı edaravon grubunda %65,4, plasebo grubunda %47,1'di. Beyin kanaması, yeniden inme ve ciddi yan etkilerde anlamlı fark görülmedi. Sonuçlar Science Bulletin dergisinde yayımlandı.",
      point="Çalışmaya pıhtı eritici ilaç ya da damardan pıhtı çıkarma tedavisi almamış ve inmesi kalpten atan pıhtıya bağlı olmayan kişiler alındı. Protokole göre çalışmayı bir ilaç firması (Suzhou Auzone Biotechnology) destekledi. Sonucun öteki hastalarda ve bu tedavilerle birlikte de geçerli olup olmadığı bilinmiyor; yeni çalışmalar gerekiyor. Bu, evde alınacak bir ilk yardım ilacı değil. Yüzde kayma, kolda güçsüzlük ya da konuşma bozukluğu başlarsa beklemeden 112'yi arayın; damar açıcı tedavilerde zaman çok önemlidir.",
      src=[("EurekAlert, 7 Eylül 2026", "https://www.eurekalert.org/news-releases/1143129"), ("ScienceDaily, Aralık 2026", "https://www.sciencedaily.com/releases/2026/12/261209060232.htm"), ("Çalışma protokolü, ClinicalTrials.gov", "https://cdn.clinicaltrials.gov/large-docs/04/NCT06648304/Prot_001.pdf")],
      rel=("İnme rehabilitasyonu rehberi", "inme-rehabilitasyonu.html")),
 dict(il=IL_PONS, g="beyin", cat="İnme", date="Haziran 2026",
      title="Dile hafif elektrik uyarımı: ABD'de inme sonrası yürüme bozukluğunda kullanım izni",
      text="Ağza yerleştirilen bir parçayla dili hafifçe uyaran PoNS cihazı, ABD'de inme sonrası süregelen yürüme bozukluğunda fizyoterapiye ek olarak kullanılmak üzere izin aldı; üretici bunu 29 Haziran 2026'da duyurdu. Cihaz reçeteyle, 22 yaş ve üzerindekilerde kullanılıyor. Birleştirilmiş analizde 12 hafta sonra yürüme puanı, fizyoterapiyle birlikte cihazı kullananlarda ortalama 5,4, sahte cihaz kullananlarda 3,3 puan arttı (en yüksek 30 puan).",
      point="Aradaki fark yaklaşık 2 puandı ve belirsizlik payı genişti (0,3–3,8); hesaba karşılaştırma grubu olmayan bir çalışmanın verileri de katıldı. Üç çalışmanın toplamı yaklaşık 150 kişiydi. Denge ölçeğinde ve düşme riskinde anlamlı fark gösterilemedi. Verilerin büyük bölümü cihazın geliştiricisinin yürüttüğü çalışmalardan geliyor. Her iki grup da fizyoterapi aldı ve ikisi de ilerledi; cihaz tek başına değil, gözetimli egzersiz programına ek olarak kullanılıyor.",
      src=[("FDA özeti (K253061)", "https://www.accessdata.fda.gov/cdrh_docs/pdf25/K253061.pdf"), ("NeurologyLive, 3 Temmuz 2026", "https://www.neurologylive.com/view/fda-clears-pons-device-stroke-rehabilitation-expanding-neurostimulation-beyond-ms-indication"), ("Practical Neurology, 2026", "https://practicalneurology.com/news/translingual-neuromodulation-device-receives-fda-510k-clearance-for-stroke-related-gait-deficit/2487643/")],
      rel=("İnme rehabilitasyonu rehberi", "inme-rehabilitasyonu.html")),
'''
if 'dict(il=IL_FRAIL,' not in s: once(' dict(il=IL_ROBO, g="tani"', N1, after=False)
if 'dict(il=IL_EDAR,' not in s: once(' dict(il=IL_TREX, g="hareket"', N2, after=False)
s = s.replace('<p class="meta">Son güncelleme: 15 Aralık 2026</p>', '<p class="meta">Son güncelleme: 16 Aralık 2026</p>')
open(B, "w", encoding="utf-8").write(s)

M = "i18n_map.py"; t = open(M, encoding="utf-8").read()
for f, en in (("uylukta-uyusma.html", "meralgia-paraesthetica.html"), ("kompleks-bolgesel-agri-sendromu.html", "complex-regional-pain-syndrome.html"), ("konusma-testi.html", "talk-test.html")):
    if f'"{f}":' not in t:
        a = '    "uc-kapi.html": "three-doors.html",\n'; assert t.count(a) == 1; t = t.replace(a, a + f'    "{f}": "{en}",\n')
open(M, "w", encoding="utf-8").write(t)
G = "agac_part.py"; g = open(G, encoding="utf-8").read()
for a, b in (('("arka-uyluk-zorlanmasi.html", "Arka uyluk zorlanması")]', '("arka-uyluk-zorlanmasi.html", "Arka uyluk zorlanması"), ("uylukta-uyusma.html", "Uylukta uyuşma ve yanma")]'),
             ("başlayan keskin ağrı kas zorlanmasını düşündürür.\",\n          [(\"kalca-yan", "başlayan keskin ağrı kas zorlanmasını düşündürür. Uyluğun ön-dış yüzünde, güç kaybı olmadan yanma ve uyuşma varsa derinin siniri sıkışmış olabilir (meralgia parestetika).\",\n          [(\"kalca-yan")):
    if b not in g: assert g.count(a) == 1, (g.count(a), a); g = g.replace(a, b)
open(G, "w", encoding="utf-8").write(g)
print("reg_aralik4 tamam")
