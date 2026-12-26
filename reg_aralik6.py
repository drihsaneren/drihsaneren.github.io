# -*- coding: utf-8 -*-
"""26 Aralık 2026 (3) turu: Gut (cond85, genel), Böbrek hastalığında egzersiz (cond86, REHAB), Düşük el (cond87, omuz),
Ayak bileği esneklik testi + Haftalık hareket planlayıcısı (self20) + 3 haber (IL_FXI, IL_BTK, IL_LIFT).
python3 reg_aralik6.py (idempotent; haber metni değişirse N1 de değişmeli)."""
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
prev = "self19_part.py"
for p in ("cond85_part.py", "cond86_part.py", "cond87_part.py", "self20_part.py"):
    if f'"{p}"' not in s:
        assert s.count(f'"{prev}", ') == 1, prev; s = s.replace(f'"{prev}", ', f'"{prev}", "{p}", ')
    prev = p
def th(x): return '<svg viewBox="0 0 320 150" aria-hidden="true">' + x + '</svg>'
BODY = 'fill="none" stroke="#8fa476" stroke-linecap="round" stroke-linejoin="round"'
GOLD = 'fill="none" stroke="#e2ab47" stroke-linecap="round" stroke-linejoin="round"'
TH = {
 "GU": th(f'<path d="M20 124 H300" stroke="#ece5cf" stroke-opacity=".3" stroke-width="4" stroke-linecap="round"/><path d="M96 14 V58 C96 76 78 88 78 104 C78 114 88 116 98 116 H262 C276 116 278 100 262 96 L232 92 C190 84 156 74 146 50 V14" {BODY} stroke-width="7"/><circle cx="226" cy="101" r="22" fill="rgba(201,107,90,.4)" stroke="#c96b5a" stroke-width="3"/><path d="M216 96 L230 90 M222 108 L238 104 M214 106 L222 114 M230 98 L236 112" {GOLD} stroke-width="3.5"/>'),
 "BH": th(f'<path d="M112 26 C80 24 66 56 72 86 C78 116 104 130 118 114 C130 100 108 92 110 76 C112 60 136 62 134 44 C133 32 124 27 112 26 Z" fill="rgba(143,164,118,.18)" stroke="#8fa476" stroke-width="6" stroke-linejoin="round"/><path d="M112 76 C130 80 134 100 134 136" {GOLD} stroke-width="5"/><circle cx="222" cy="28" r="11" fill="#8fa476"/><path d="M220 42 L214 80 M219 52 L200 66 M219 52 L238 64 L250 56 M214 80 L198 104 L186 128 M214 80 L232 100 L232 128" {BODY} stroke-width="8"/>'),
 "DE": th(f'<path d="M20 62 H150" {BODY} stroke-width="17"/><path d="M150 62 C168 66 176 82 180 104" {BODY} stroke-width="15"/><path d="M178 100 L172 130 M184 102 L184 134 M190 100 L196 130" {BODY} stroke-width="6"/><path d="M212 104 C230 88 232 64 220 46 M220 46 L212 56 M220 46 L231 52" {GOLD} stroke-width="4" stroke-dasharray="7 6"/><path d="M34 46 C70 36 100 74 146 48" {GOLD} stroke-width="4"/>'),
 "AB": th(f'<path d="M244 8 V136" stroke="#ece5cf" stroke-opacity=".5" stroke-width="7" stroke-linecap="round"/><path d="M50 136 H244" stroke="#ece5cf" stroke-opacity=".35" stroke-width="4" stroke-linecap="round"/><path d="M136 130 H188 M142 126 L232 72 L160 26" {BODY} stroke-width="10"/><path d="M196 114 H236 M201 109 L196 114 L201 119 M231 109 L236 114 L231 119" {GOLD} stroke-width="3.5"/>'),
 "HP": th('<rect x="58" y="22" width="204" height="110" rx="14" fill="none" stroke="#8fa476" stroke-width="6"/><path d="M58 50 H262" stroke="#8fa476" stroke-width="5"/>' + "".join(f'<rect x="{74+i*26}" y="{118-h}" width="16" height="{h}" rx="4" fill="{c}"/>' for i, (h, c) in enumerate([(30, "#e2ab47"), (12, "#ece5cf"), (44, "#e2ab47"), (12, "#ece5cf"), (30, "#e2ab47"), (52, "#e2ab47"), (18, "#ece5cf")])) + '<path d="M100 12 V32 M220 12 V32" stroke="#ece5cf" stroke-opacity=".7" stroke-width="6" stroke-linecap="round"/>'),
}
CARDS = [
 ("C_GU", "GU", "C_SNB = KC(", "gut-hastaligi.html", "Hastalık rehberi", "Gut hastalığı", "Bir gecede kızarıp şişen eklem: atak sırasında ne yapılır, ürik asit hedefi nedir, diyet ne kadar işe yarar?"),
 ("C_DE", "DE", "C_SNB = KC(", "dusuk-el.html", "Hastalık rehberi", "Düşük el", "Bileğinizi ve parmaklarınızı kaldıramıyor musunuz? İnmeden farkı, atel, iyileşme süresi ve dört hareket."),
 ("C_BH", "BH", "C_SNB = KC(", "bobrek-hastaligi-egzersiz.html", "Rehabilitasyon rehberi", "Böbrek hastalığında egzersiz", "Diyalize girmeden, diyalizde ve nakilden sonra: ne kadar, ne zaman, neye dikkat ederek?"),
 ("C_AB", "AB", "C_GC = KC(", "ayak-bilegi-esneklik-testi.html", "Kendine iyi bak", "Ayak bileği esneklik testi", "Dizinizi duvara değdirin, uzaklığı ölçün; yaşınızın ortalamasıyla ve öbür ayağınızla karşılaştırın."),
 ("C_HP", "HP", "C_GC = KC(", "haftalik-hareket-plani.html", "Kendine iyi bak", "Haftalık hareket planlayıcısı", "Günlerinizi doldurun: tempolu hareket, güç, denge. Hedefe ne kadar kaldığını görün."),
]
for c, k, a, href, kind, title, text in CARDS:
    if f"{c} = KC(" not in s:
        i = s.index("\n", s.index(a)) + 1
        s = s[:i] + f"TH_{k} = '''{TH[k]}'''\n{c} = KC(\"{href}\", TH_{k}, \"{kind}\", \"{title}\", \"{text}\")\n" + s[i:]
    once("TOPICS = {\n", f'    "{href}": ("{kind}", "{title}"),\n')
    add_set("SELF_PAGES" if kind == "Kendine iyi bak" else "KOSE_PAGES", href)
for a, b in (('(C_RA, "genel"), ', '(C_GU, "genel"), '), ('(C_CU, "omuz"), ', '(C_DE, "omuz"), ')):
    if b not in s: once(a, b)
if "C_HF, C_BH, " not in s: assert s.count("C_HF, C_DIA") == 1; s = s.replace("C_HF, C_DIA", "C_HF, C_BH, C_DIA")
if "C_HP, C_EG" not in s: assert s.count("C_GC, C_EG, ") == 1; s = s.replace("C_GC, C_EG, ", "C_GC, C_HP, C_EG, C_AB, ")
if '"ayak-bilegi-esneklik-testi.html", "topuk' not in s:
    s = s.replace('("Kendinizi ölçün", ["topuk-kaldirma', '("Kendinizi ölçün", ["ayak-bilegi-esneklik-testi.html", "topuk-kaldirma', 1)
    s = s.replace('("Günlük hayat için", ["ev-guvenligi.html"', '("Günlük hayat için", ["haftalik-hareket-plani.html", "ev-guvenligi.html"', 1)
for h, n in (("gut-hastaligi.html", "Gut hastalığı"), ("dusuk-el.html", "Düşük el"), ("bobrek-hastaligi-egzersiz.html", "Böbrek hastalığı"), ("ayak-bilegi-esneklik-testi.html", "Bilek esneklik testi"), ("haftalik-hareket-plani.html", "Haftalık plan")):
    once("PILL = {\n", f'    "{h}": "{n}",\n')
REL = {"gut-hastaligi.html": ["ayak-basparmagi-kireclenmesi.html", "romatoid-artrit.html", "bobrek-hastaligi-egzersiz.html"],
 "dusuk-el.html": ["karpal-tunel-sendromu.html", "kubital-tunel-sendromu.html", "inme-rehabilitasyonu.html", "dusuk-ayak.html"],
 "bobrek-hastaligi-egzersiz.html": ["yuksek-tansiyon.html", "diyabette-egzersiz.html", "kalp-yetmezligi.html", "konusma-testi.html"],
 "ayak-bilegi-esneklik-testi.html": ["topuk-kaldirma-testi.html", "ayak-bilegi-burkulmasi.html", "denge-testi.html"],
 "haftalik-hareket-plani.html": ["hareket.html", "guc-devresi.html", "konusma-testi.html", "kucuk-adimlar.html"]}
for f, l in REL.items():
    if f'    "{f}": [' not in s: once("RELATED = {\n", f'    "{f}": [' + ", ".join(f'"{x}"' for x in l) + "],\n")
for f, x in (("ayak-basparmagi-kireclenmesi.html", "gut-hastaligi.html"), ("kubital-tunel-sendromu.html", "dusuk-el.html"), ("dusuk-ayak.html", "dusuk-el.html"), ("diyabette-egzersiz.html", "bobrek-hastaligi-egzersiz.html"), ("ayak-bilegi-burkulmasi.html", "ayak-bilegi-esneklik-testi.html"), ("topuk-kaldirma-testi.html", "ayak-bilegi-esneklik-testi.html"), ("hareket.html", "haftalik-hareket-plani.html"), ("konusma-testi.html", "haftalik-hareket-plani.html")):
    m = re.search(rf'^    "{re.escape(f)}": \[([^\]]*)\]', s, re.M); assert m, f
    if f'"{x}"' not in m.group(1): s = s[:m.end() - 1] + f', "{x}"' + s[m.end() - 1:]

IL = """IL_FXI = '''<svg viewBox="0 0 320 180" aria-hidden="true"><rect width="320" height="180" fill="#223020"/>
<path d="M20 60 H300 M20 124 H300" stroke="#8fa476" stroke-width="7" stroke-linecap="round"/>
<g fill="rgba(201,107,90,.55)" stroke="#c96b5a" stroke-width="3"><ellipse cx="60" cy="92" rx="17" ry="11"/><ellipse cx="108" cy="82" rx="17" ry="11"/><ellipse cx="104" cy="108" rx="17" ry="11"/></g>
<path d="M150 118 C146 92 168 84 180 92 C194 82 212 92 208 118 Z" fill="rgba(226,171,71,.3)" stroke="#e2ab47" stroke-width="4" stroke-dasharray="7 5"/>
<g transform="rotate(-24 254 38)"><rect x="226" y="26" width="56" height="24" rx="12" fill="#ece5cf"/><path d="M254 26 H270 A12 12 0 0 1 270 50 H254 Z" fill="#e2ab47"/></g><path d="M236 62 L208 84" stroke="#ece5cf" stroke-width="3" stroke-dasharray="5 5" stroke-linecap="round"/></svg>'''
IL_BTK = '''<svg viewBox="0 0 320 180" aria-hidden="true"><rect width="320" height="180" fill="#223020"/>
<circle cx="52" cy="90" r="22" fill="rgba(143,164,118,.25)" stroke="#8fa476" stroke-width="6"/><path d="M52 68 V46 M34 78 L18 64 M34 102 L18 118 M52 112 V136" stroke="#8fa476" stroke-width="5" stroke-linecap="round"/><path d="M74 90 H290" stroke="#e2ab47" stroke-width="5" stroke-linecap="round"/>
<g fill="#8fa476"><rect x="86" y="77" width="44" height="26" rx="13"/><rect x="140" y="77" width="44" height="26" rx="13"/><rect x="248" y="77" width="34" height="26" rx="13"/></g><rect x="194" y="77" width="44" height="26" rx="13" fill="none" stroke="#c96b5a" stroke-width="3" stroke-dasharray="6 5"/>
<path d="M190 130 C190 146 206 154 216 158 C226 154 242 146 242 130 L216 122 Z" fill="rgba(236,229,207,.14)" stroke="#ece5cf" stroke-width="4" stroke-linejoin="round"/></svg>'''
IL_LIFT = '''<svg viewBox="0 0 320 180" aria-hidden="true"><rect width="320" height="180" fill="#223020"/>
<path d="M40 158 H280" stroke="rgba(236,229,207,.3)" stroke-width="4" stroke-linecap="round"/><path d="M48 40 H178 M60 22 V58 M166 22 V58" stroke="#e2ab47" stroke-width="8" stroke-linecap="round"/>
<circle cx="113" cy="58" r="13" fill="#8fa476"/><path d="M84 42 L90 78 H136 L142 42 M113 78 V114 M113 114 L92 154 M113 114 L134 154" fill="none" stroke="#8fa476" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="238" cy="96" r="38" fill="none" stroke="#ece5cf" stroke-opacity=".7" stroke-width="6"/><path d="M238 96 V70 M238 96 L258 108" stroke="#e2ab47" stroke-width="6" stroke-linecap="round"/></svg>'''
"""
if "IL_FXI = " not in s: once("NEWS = [\n", IL, after=False)
N1 = ''' dict(il=IL_FXI, g="beyin", cat="İnme", date="Kasım 2026",
      title="İnmenin yinelenmesine karşı yeni bir ilaç sınıfı ABD'de onay aldı",
      text="ABD Gıda ve İlaç Dairesi (FDA) 9 Kasım 2026'da asundeksian adlı hapı onayladı. İlaç, pıhtılaşmanın faktör XIa adlı basamağını hedefleyen ve ABD'de onay alan ilk ilaç. Onay, damar tıkanıklığına bağlı inme ya da yüksek riskli geçici iskemik atak geçiren 12.327 kişilik OCEANIC-STROKE çalışmasına dayanıyor. İlk 72 saat içinde kan pulcuklarının kümeleşmesini engelleyen olağan tedaviye asundeksian eklenenlerin %6,2'si, sahte ilaç eklenenlerin %8,4'ü yeniden damar tıkanıklığına bağlı inme geçirdi. Ciddi kanama oranı benzerdi (%1,9 ve %1,7).",
      point="Yani yaklaşık 100 kişiden 2'sinde yeni bir inme önlendi. İlaç, kalpteki pıhtıya bağlı olmayan ve çok ağır olmayan inmelerde ve yüksek riskli geçici iskemik atakta, kan pulcuğu ilacıyla birlikte onaylı; kalp ritmi bozukluğunda (atriyal fibrilasyon) kullanılmıyor. Mide-bağırsak kanaması biraz daha sıktı, orta ve ağır karaciğer yetmezliğinde önerilmiyor. Çalışmayı üretici Bayer destekledi ve ortanca izlem yaklaşık bir buçuk yıldı; daha uzun dönem sonuçlar gerekiyor. Kullandığınız kan sulandırıcıyı değiştirmeyin; sorularınızı hekiminize danışın.",
      src=[("New England Journal of Medicine, Nisan 2026 (özet)", "https://experts.mcmaster.ca/scholarly-works/3893116"), ("Amerikan Kardiyoloji Koleji, 22 Nisan 2026", "https://www.acc.org/latest-in-cardiology/journal-scans/2026/04/22/11/23/oceanic-stroke"), ("TCTMD, 10 Kasım 2026", "https://www.tctmd.com/news/asundexian-first-factor-xia-inhibitor-gain-fda-approval"), ("NeurologyLive, Kasım 2026", "https://www.neurologylive.com/view/fda-approves-asundexian-treatment-secondary-stroke-prevention")],
      rel=("İnme rehabilitasyonu rehberi", "inme-rehabilitasyonu.html")),
 dict(il=IL_BTK, g="beyin", cat="Multipl skleroz", date="Ekim 2026",
      title="MS'te yeni bir hap, iki büyük çalışmada atakları azalttı",
      text="Ataklarla seyreden multipl sklerozda remibrutinib adlı hap, yaklaşık 2.000 kişinin katıldığı iki eş çalışmada, hâlen kullanılan teriflunomid ilacıyla karşılaştırıldı. Yıllık atak oranı bir çalışmada 0,073'e karşı 0,112, öbüründe 0,080'e karşı 0,116 oldu; yani yaklaşık üçte bir daha az. Karaciğer testlerinde belirgin yükselme remibrutinib grubunda daha seyrekti (%2,0'a karşı %7,4). Sonuçlar 23 Ekim 2026'da Toronto'daki MS kongresinde sunuldu ve The Lancet'te yayımlandı.",
      point="İki grupta da ataklar zaten seyrekti: fark, 25–28 kişide yılda yaklaşık bir atak demek. Engelliliğin ilerlemesindeki azalma umut verici ama daha zayıf bir kanıt. İlaç Ekim 2026 itibarıyla MS için onaylı değildi. Çalışmaları üretici Novartis yürüttü; karşılaştırma da orta etkili bir ilaçla yapıldı, daha güçlü tedavilerle değil. MS ilacınızı hekiminizle konuşmadan bırakmayın ya da değiştirmeyin.",
      src=[("NeurologyLive, Ekim 2026", "https://www.neurologylive.com/view/remibrutinib-lowers-relapse-rate-vs-teriflunomide-relapsing-ms"), ("Practical Neurology, 2026", "https://practicalneurology.com/news/new-findings-from-the-remodel-studies-of-remibrutinib-reported-at-mstoronto2026/2488844/")],
      rel=("MS'te egzersiz rehberi", "multipl-skleroz.html")),
'''
N2 = ''' dict(il=IL_LIFT, g="hareket", cat="Güç egzersizi", date="Haziran 2026",
      title="Haftada 90–120 dakika güç egzersizi daha uzun yaşamla ilişkili bulundu",
      text="British Journal of Sports Medicine'de yayımlanan araştırma, ABD'de 147.374 sağlık çalışanını 30 yıla kadar izledi. Haftada 90–119 dakika güç egzersizi yaptığını söyleyenlerde ölüm, hiç yapmayanlara göre %13 daha seyrekti; 120 dakikanın üstünde ek bir azalma görülmedi. Dayanıklılık egzersizini güç egzersiziyle birleştirenlerde hayati risk %45'e varan oranda daha düşüktü; çok yüksek düzeyde dayanıklılık egzersizi yapanlarda ise güç egzersizinin ek katkısı görülmedi.",
      point="Bu bir gözlem çalışması: güç egzersizinin yaşamı uzattığını kanıtlamaz. Süreler kişilerin kendi beyanına dayanıyor, katılımcıların çoğu kadındı ve hepsi sağlık çalışanıydı. Haftada 2 gün 45–60 dakika bu süreye karşılık gelir; ama daha azı da boşuna değil. Yeni başlıyorsanız birkaç hareketle ve hafif yükle başlayın.",
      src=[("BMJ Group / EurekAlert, Haziran 2026", "https://www.eurekalert.org/news-releases/1130129"), ("Harvard Health", "https://www.health.harvard.edu/exercise-and-fitness/strength-training-over-decades-linked-to-longer-life"), ("British Journal of Sports Medicine", "https://doi.org/10.1136/bjsports-2025-110503")],
      rel=("Evde güç devresi", "guc-devresi.html")),
'''
if 'dict(il=IL_FXI,' not in s: once(' dict(il=IL_CSF, g="beyin"', N1, after=False)
if 'dict(il=IL_LIFT,' not in s: once(' dict(il=IL_SCSARM,', N2, after=False)
open(B, "w", encoding="utf-8").write(s)

M = "i18n_map.py"; t = open(M, encoding="utf-8").read()
for f, en in (("gut-hastaligi.html", "gout.html"), ("dusuk-el.html", "wrist-drop.html"), ("bobrek-hastaligi-egzersiz.html", "kidney-disease-exercise.html"), ("ayak-bilegi-esneklik-testi.html", "ankle-mobility-test.html"), ("haftalik-hareket-plani.html", "weekly-activity-planner.html")):
    if f'"{f}":' not in t:
        a = '    "uc-kapi.html": "three-doors.html",\n'; assert t.count(a) == 1; t = t.replace(a, a + f'    "{f}": "{en}",\n')
open(M, "w", encoding="utf-8").write(t)
G = "agac_part.py"; g = open(G, encoding="utf-8").read()
for a, b in (('("dirsek-bursiti.html", "Dirsek bursiti")]', '("dirsek-bursiti.html", "Dirsek bursiti")]'),
  ('("el-bilegi-kirigi.html", "El bileği kırığı sonrası")]', '("el-bilegi-kirigi.html", "El bileği kırığı sonrası"), ("dusuk-el.html", "Düşük el")]'),
  ('hareket ve güç düzenli egzersizle geri gelir.",', 'hareket ve güç düzenli egzersizle geri gelir. Bileğinizi ve parmaklarınızı birden kaldıramaz olduysanız (düşük el) inme olmadığından emin olmak için beklemeden acil servise gidin; yüzde kayma ya da konuşma bozukluğu varsa 112\'yi arayın.",'),
  ('("morton-noromasi.html", "Morton nöroması")]),', '("morton-noromasi.html", "Morton nöroması"), ("gut-hastaligi.html", "Gut hastalığı", "Genel")]),')):
    if b not in g: assert g.count(a) == 1, (g.count(a), a); g = g.replace(a, b)
open(G, "w", encoding="utf-8").write(g)
print("reg_aralik6 tamam")
