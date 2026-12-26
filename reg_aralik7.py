# -*- coding: utf-8 -*-
"""26 Aralık 2026 (4) turu: Polimiyalji (cond88, genel), Diz bursiti (cond89, diz), Bacak ampütasyonu (cond90, REHAB),
Kol bükme testi + Baston/yürüteç ayarı (self21) + 3 haber (IL_CRYPTO, IL_DEMINC, IL_BREAK).
python3 reg_aralik7.py (idempotent; haber metni değişirse N1–N3 de değişmeli)."""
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
prev = "self20_part.py"
for p in ("cond88_part.py", "cond89_part.py", "cond90_part.py", "self21_part.py"):
    if f'"{p}"' not in s:
        assert s.count(f'"{prev}", ') == 1, prev; s = s.replace(f'"{prev}", ', f'"{prev}", "{p}", ')
    prev = p
def th(x): return '<svg viewBox="0 0 320 150" aria-hidden="true">' + x + '</svg>'
BODY = 'fill="none" stroke="#8fa476" stroke-linecap="round" stroke-linejoin="round"'
GOLD = 'fill="none" stroke="#e2ab47" stroke-linecap="round" stroke-linejoin="round"'
TH = {
 "PY": th(f'<circle cx="160" cy="24" r="13" fill="#8fa476"/><path d="M118 50 H202 M160 42 V104 M136 104 H184 M118 50 L108 96 M202 50 L212 96 M138 104 L134 142 M182 104 L186 142" {BODY} stroke-width="9"/><g fill="rgba(226,171,71,.35)" stroke="#e2ab47" stroke-width="3"><circle cx="118" cy="50" r="13"/><circle cx="202" cy="50" r="13"/><circle cx="138" cy="104" r="12"/><circle cx="182" cy="104" r="12"/></g><circle cx="262" cy="44" r="22" fill="none" stroke="#ece5cf" stroke-opacity=".6" stroke-width="4"/><path d="M262 32 V44 L271 50" stroke="#ece5cf" stroke-opacity=".8" stroke-width="4" fill="none" stroke-linecap="round"/>'),
 "PB": th(f'<path d="M46 34 L170 48" {BODY} stroke-width="24"/><path d="M172 54 L150 138" {BODY} stroke-width="20"/><circle cx="176" cy="48" r="13" fill="#ece5cf"/><path d="M190 30 C214 32 216 66 190 72 C196 58 196 44 190 30 Z" fill="rgba(226,171,71,.55)" stroke="#e2ab47" stroke-width="3.5"/><path d="M232 34 L246 26 M236 51 H252 M232 68 L246 76" {GOLD} stroke-width="4"/>'),
 "AM": th(f'<path d="M24 134 H296" stroke="#ece5cf" stroke-opacity=".3" stroke-width="4" stroke-linecap="round"/><circle cx="150" cy="24" r="12" fill="#8fa476"/><path d="M150 40 V82 M150 48 L124 70 M150 48 L176 70 M150 82 L136 108 L136 130 M150 82 L164 106" {BODY} stroke-width="9"/><path d="M164 106 V126" {GOLD} stroke-width="7"/><path d="M158 131 H180" {GOLD} stroke-width="7"/><path d="M96 74 H124 M176 74 H204 M100 74 V132 M200 74 V132" stroke="#ece5cf" stroke-opacity=".55" stroke-width="5" stroke-linecap="round"/>'),
 "ARM": th(f'<path d="M70 126 L150 112 L196 40" {BODY} stroke-width="20"/><path d="M104 108 C116 88 138 86 148 100" {BODY} stroke-width="7"/><path d="M172 26 L224 58" stroke="#e2ab47" stroke-width="7" stroke-linecap="round"/><path d="M166 34 L178 16 M218 68 L230 48" stroke="#e2ab47" stroke-width="13" stroke-linecap="round"/><path d="M222 118 C250 104 258 82 248 62 M238 68 L247 60 L254 71" fill="none" stroke="#ece5cf" stroke-opacity=".7" stroke-width="4" stroke-dasharray="7 6" stroke-linecap="round"/>'),
 "BST": th(f'<path d="M40 136 H280" stroke="#ece5cf" stroke-opacity=".3" stroke-width="4" stroke-linecap="round"/><circle cx="132" cy="22" r="12" fill="#8fa476"/><path d="M132 38 V82 M132 82 L116 132 M132 82 L150 132 M132 44 L156 62 L168 80" {BODY} stroke-width="9"/><path d="M156 82 H180 M170 82 V130" {GOLD} stroke-width="6"/><path d="M200 82 H218 M200 134 H218 M209 88 V128 M204 93 L209 87 L214 93 M204 123 L209 129 L214 123" fill="none" stroke="#ece5cf" stroke-opacity=".7" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'),
}
CARDS = [
 ("C_PY", "PY", "C_SNB = KC(", "polimiyalji-romatika.html", "Hastalık rehberi", "Polimiyalji romatika", "50 yaşından sonra iki omuzda ve kalçada sabah tutukluğu: tanı, tedavi süresi, hareket ve gözü tehdit eden işaretler."),
 ("C_PB", "PB", "C_SNB = KC(", "diz-bursiti.html", "Hastalık rehberi", "Diz kapağı bursiti", "Diz kapağının önünde yumuşak şişlik: enfeksiyondan nasıl ayrılır, ne zaman geçer, diz üstünde çalışanlar ne yapmalı?"),
 ("C_AMP", "AMP", "C_SNB = KC(", "ampute-rehabilitasyonu.html", "Rehabilitasyon rehberi", "Bacak ampütasyonu sonrası", "Eklemi düz tutmak, güdük bakımı, hayalet ağrı, düşmeyi önleme ve proteze giden yol."),
 ("C_ARM", "ARM", "C_GC = KC(", "kol-bukme-testi.html", "Kendine iyi bak", "30 saniye kol bükme testi", "Küçük bir ağırlıkla kol gücünüzü ölçün, yaşınızdakilerle karşılaştırın."),
 ("C_BST", "BST", "C_GC = KC(", "baston-yurutec-ayari.html", "Kendine iyi bak", "Baston ve yürüteç ayarı", "Boyu doğru mu, hangi elde tutulur, merdivende önce hangi bacak? İki ölçüyle ayarlayın."),
]
TH["AMP"] = TH.pop("AM")
for c, k, a, href, kind, title, text in CARDS:
    if f"{c} = KC(" not in s:
        assert f"TH_{k} = " not in s, k
        i = s.index("\n", s.index(a)) + 1
        s = s[:i] + f"TH_{k} = '''{TH[k]}'''\n{c} = KC(\"{href}\", TH_{k}, \"{kind}\", \"{title}\", \"{text}\")\n" + s[i:]
    once("TOPICS = {\n", f'    "{href}": ("{kind}", "{title}"),\n')
    add_set("SELF_PAGES" if kind == "Kendine iyi bak" else "KOSE_PAGES", href)
for a, b in (('(C_GU, "genel"), ', '(C_PY, "genel"), '), ('(C_PFP, "diz"), ', '(C_PB, "diz"), ')):
    if b not in s: once(a, b)
if "C_HIPFX, C_AMP" not in s: assert s.count("C_SCI, C_GBS, C_HIPFX, ") == 1; s = s.replace("C_SCI, C_GBS, C_HIPFX, ", "C_SCI, C_GBS, C_HIPFX, C_AMP, ")
if "C_GC, C_BST" not in s: assert s.count("C_GC, C_HP, C_EG, ") == 1; s = s.replace("C_GC, C_HP, C_EG, ", "C_GC, C_BST, C_HP, C_EG, C_ARM, ")
if '("Kendinizi ölçün", ["kol-bukme' not in s:
    s = s.replace('("Kendinizi ölçün", [', '("Kendinizi ölçün", ["kol-bukme-testi.html", ', 1)
    s = s.replace('("Günlük hayat için", [', '("Günlük hayat için", ["baston-yurutec-ayari.html", ', 1)
for h, n in (("polimiyalji-romatika.html", "Polimiyalji"), ("diz-bursiti.html", "Diz kapağı bursiti"), ("ampute-rehabilitasyonu.html", "Bacak ampütasyonu"), ("kol-bukme-testi.html", "Kol bükme testi"), ("baston-yurutec-ayari.html", "Baston ayarı")):
    once("PILL = {\n", f'    "{h}": "{n}",\n')
REL = {"polimiyalji-romatika.html": ["fibromiyalji.html", "romatoid-artrit.html", "donuk-omuz.html", "kemik-erimesi.html"],
 "diz-bursiti.html": ["diz-onu-agrisi.html", "baker-kisti.html", "gut-hastaligi.html", "dirsek-bursiti.html"],
 "ampute-rehabilitasyonu.html": ["dusme-onleme.html", "periferik-arter-hastaligi.html", "diyabetik-noropati.html", "ev-guvenligi.html"],
 "kol-bukme-testi.html": ["sandalye-testi.html", "guc-devresi.html", "sarkopeni.html"],
 "baston-yurutec-ayari.html": ["ev-guvenligi.html", "dusme-riski-testi.html", "denge-testi.html", "dusme-onleme.html"]}
for f, l in REL.items():
    if f'    "{f}": [' not in s: once("RELATED = {\n", f'    "{f}": [' + ", ".join(f'"{x}"' for x in l) + "],\n")
for f, x in (("fibromiyalji.html", "polimiyalji-romatika.html"), ("romatoid-artrit.html", "polimiyalji-romatika.html"), ("diz-onu-agrisi.html", "diz-bursiti.html"), ("dirsek-bursiti.html", "diz-bursiti.html"), ("periferik-arter-hastaligi.html", "ampute-rehabilitasyonu.html"), ("diyabetik-noropati.html", "ampute-rehabilitasyonu.html"), ("sandalye-testi.html", "kol-bukme-testi.html"), ("sarkopeni.html", "kol-bukme-testi.html"), ("ev-guvenligi.html", "baston-yurutec-ayari.html"), ("dusme-onleme.html", "baston-yurutec-ayari.html")):
    m = re.search(rf'^    "{re.escape(f)}": \[([^\]]*)\]', s, re.M); assert m, f
    if f'"{x}"' not in m.group(1): s = s[:m.end() - 1] + f', "{x}"' + s[m.end() - 1:]

IL = """IL_CRYPTO = '''<svg viewBox="0 0 320 180" aria-hidden="true"><rect width="320" height="180" fill="#223020"/>
<path d="M30 146 H292" stroke="rgba(236,229,207,.3)" stroke-width="4" stroke-linecap="round"/><path d="M58 98 C40 98 34 78 46 66 C42 48 62 36 76 44 C88 30 112 36 114 52 C130 56 132 78 118 86 C116 100 96 106 86 98 C78 106 64 106 58 98 Z" fill="rgba(143,164,118,.22)" stroke="#8fa476" stroke-width="5"/>
<path d="M76 62 C76 50 96 50 96 62 C96 71 86 70 86 79" fill="none" stroke="#e2ab47" stroke-width="5" stroke-linecap="round"/><circle cx="86" cy="89" r="3" fill="#e2ab47"/>
<g fill="none" stroke="#e2ab47" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"><path d="M160 130 L200 116 L240 96 L282 70"/></g><g fill="#223020" stroke="#e2ab47" stroke-width="4"><circle cx="160" cy="130" r="6"/><circle cx="200" cy="116" r="6"/><circle cx="240" cy="96" r="6"/></g>
<path d="M282 60 C276 48 260 50 260 62 C260 74 274 80 282 88 C290 80 304 74 304 62 C304 50 288 48 282 60 Z" fill="rgba(201,107,90,.55)" stroke="#c96b5a" stroke-width="3.5" transform="translate(0 -14)"/></svg>'''
IL_DEMINC = '''<svg viewBox="0 0 320 180" aria-hidden="true"><rect width="320" height="180" fill="#223020"/>
<circle cx="104" cy="90" r="56" fill="rgba(143,164,118,.14)" stroke="#8fa476" stroke-width="5"/><path d="M48 90 H160 M104 34 C76 62 76 118 104 146 M104 34 C132 62 132 118 104 146 M58 58 C86 72 122 72 150 58 M58 122 C86 108 122 108 150 122" fill="none" stroke="#8fa476" stroke-opacity=".6" stroke-width="3"/>
<g fill="#c96b5a"><circle cx="82" cy="78" r="5"/><circle cx="124" cy="70" r="5"/><circle cx="112" cy="104" r="5"/><circle cx="72" cy="112" r="5"/><circle cx="136" cy="100" r="5"/></g>
<path d="M190 148 H296" stroke="rgba(236,229,207,.4)" stroke-width="4" stroke-linecap="round"/><rect x="204" y="100" width="30" height="46" rx="5" fill="#8fa476"/><rect x="252" y="46" width="30" height="100" rx="5" fill="none" stroke="#e2ab47" stroke-width="4" stroke-dasharray="8 6"/></svg>'''
IL_BREAK = '''<svg viewBox="0 0 320 180" aria-hidden="true"><rect width="320" height="180" fill="#223020"/>
<path d="M30 156 H290" stroke="rgba(236,229,207,.3)" stroke-width="4" stroke-linecap="round"/><g opacity=".5"><path d="M44 156 V104 H92 V156 M44 104 V66" fill="none" stroke="#ece5cf" stroke-width="5" stroke-linecap="round"/><circle cx="64" cy="48" r="10" fill="#8fa476"/><path d="M62 62 L62 100 H92 L94 152" fill="none" stroke="#8fa476" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></g>
<circle cx="160" cy="84" r="34" fill="none" stroke="#ece5cf" stroke-opacity=".6" stroke-width="5"/><path d="M160 84 V50 A34 34 0 0 1 177 54.5 Z" fill="#e2ab47"/><path d="M160 84 V60 M160 84 L176 92" stroke="#ece5cf" stroke-width="4" stroke-linecap="round"/>
<circle cx="246" cy="42" r="11" fill="#8fa476"/><path d="M244 58 L240 98 M240 98 L258 124 L262 152 M240 98 L228 126 L212 148 M244 66 L262 82 L276 78 M244 66 L228 84 L218 96" fill="none" stroke="#8fa476" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg>'''
"""
if "IL_CRYPTO = " not in s: once("NEWS = [\n", IL, after=False)
N1 = ''' dict(il=IL_CRYPTO, g="beyin", cat="İnme", date="Aralık 2026",
      title="Nedeni bulunamayan inmelerden sonra kalp-damar riski yıllar içinde birikiyor",
      text="Tüm incelemelere rağmen nedeni belirlenemeyen inmelere “kriptojenik inme” deniyor. JAMA Neurology'de 14 Aralık 2026'da yayımlanan derleme, bu tür inme ya da geçici iskemik atak geçiren 57.577 kişinin verisini birleştirdi. Ortanca 2,5 yıllık izlemde katılımcıların yaklaşık %14'ünde ciddi bir kalp-damar olayı (yeni inme, kalp krizi, kalp yetmezliği gibi) görüldü. Olağan tedavi alanlarda toplam oran, izlemi 1–2 yıl olan verilerde %11, 2–5 yıl olanlarda %17 idi; inme ya da geçici iskemik atağın yinelenmesi için sırasıyla %7 ve %10.",
      point="Sonuç, izlemin ve korunmanın ilk aylardan sonra da sürmesi gerektiğini düşündürüyor. Oranlar farklı ülkelerdeki farklı çalışmaların ortalaması; tek bir kişinin riskini söylemez. Biz yalnızca makalenin özetine ulaşabildik. İnme geçirdiyseniz ilaçlarınızı kendiniz bırakmayın; tansiyon, kolesterol, şeker, sigara ve hareket için uzun vadeli planınızı hekiminizle konuşun. Çarpıntı ya da düzensiz nabız fark ederseniz haber verin.",
      src=[("JAMA Neurology, 14 Aralık 2026 (özet)", "https://jamanetwork.com/journals/jamaneurology/article-abstract/2857846"), ("PubMed", "https://pubmed.ncbi.nlm.nih.gov/43185222")],
      rel=("İnme rehabilitasyonu rehberi", "inme-rehabilitasyonu.html")),
'''
N2 = ''' dict(il=IL_DEMINC, g="beyin", cat="Demans", date="Ekim 2026",
      title="Dünyada yılda yaklaşık 11,4 milyon yeni demans olgusu ortaya çıkıyor",
      text="JAMA Neurology'de yayımlanan analiz, 18 ülke ya da bölgeden 22 toplum araştırmasını birleştirdi: 60 yaş ve üzerinde, başlangıçta demansı olmayan 38.418 kişi. İzlem boyunca 3.001 kişide demans gelişti. Yaş ve cinsiyete göre ayarlanan hız 1.000 kişide yılda 9,7 oldu; bu, 2023 için yaklaşık 11,4 milyon yeni olgu demek. Hız kadınlarda (10,6) erkeklerden (8,6), düşük ve orta gelirli ülkelerde (13,6) yüksek gelirli ülkelerden (8,3) daha yüksekti. Nüfus yaşlandıkça yıllık sayı 2050'de 24,7 milyona çıkabilir.",
      point="2050 sayısı bir tahmin: her yaştaki riskin bugünkü gibi kalacağını varsayıyor, yani artış yalnızca nüfusun yaşlanmasından geliyor. Katılımcılar 1990–2011 arasında alınmıştı, Orta Doğu'dan hiç araştırma yoktu ve çalışmalar arasında büyük fark vardı; Türkiye için doğrudan bir sayı vermez.",
      src=[("JAMA Neurology, Ekim 2026 (özet)", "https://jamanetwork.com/journals/jamaneurology/article-abstract/2854983"), ("NIHR Dementia Researcher, Ekim 2026", "https://www.dementiaresearcher.nihr.ac.uk/global-dementia-incidence-11-4-million-new-cases/"), ("EMJ, 19 Ekim 2026", "https://www.emjreviews.com/neurology/news/global-dementia-cases-set-to-more-than-double-by-2050/")],
      rel=("Demansta egzersiz rehberi", "demans-egzersiz.html")),
'''
N3 = ''' dict(il=IL_BREAK, g="hareket", cat="Oturma", date="Haziran 2026",
      title="Saatte bir 5 dakikalık yürüyüş molası: yarar ile uygulanabilirlik arasında iyi bir denge olabilir",
      text="ABD'de bir radyo programının dinleyicileriyle yürütülen araştırmada 11.484 yetişkin, iki hafta boyunca 30, 60 ya da 120 dakikada bir 5 dakikalık yürüyüş molası verdi. Molaların sıklığını kendileri seçti. Üç grupta da yorgunluk azaldı, olumlu duygular arttı; mola sıklaştıkça değişim büyüdü. Ama plana uymak zordu: hedeflenen molaların en az dörtte üçünü yapabilenler yarım saatlik grupta yaklaşık %10, saatlik grupta %24, iki saatlik grupta %46 idi. Araştırmacılar saatte bir molayı, yarar ile yapılabilirlik arasındaki en iyi denge olarak gösterdi. İş verimi bozulmadı.",
      point="Mola vermeyen bir karşılaştırma grubu yoktu ve gruplar kurayla ayrılmadı; bu yüzden iyileşmenin ne kadarının moladan geldiği bilinmiyor. Sonuçlar kişilerin kendi bildirimlerine dayanıyor, süre iki haftaydı, katılımcıların çoğu yüksek eğitimli kadınlardı. Yine de denemesi kolay: telefonunuza saatte bir hatırlatıcı kurun, koridorda birkaç tur atın.",
      src=[("British Journal of Sports Medicine, Haziran 2026 (tam metin)", "https://press.psprings.co.uk/bjsm/june/bjsm111221.pdf"), ("BMJ Group, Haziran 2026", "https://bmjgroup.com/hourly-movement-breaks-feasible-and-effective-for-mitigating-sedentary-harms/"), ("News-Medical, 24 Haziran 2026", "https://www.news-medical.net/news/20260624/Hourly-movement-breaks-effectively-counter-harms-of-prolonged-sitting.aspx")],
      rel=("Mola zamanlayıcısı", "mola-zamanlayicisi.html")),
'''
if 'dict(il=IL_CRYPTO,' not in s: once(' dict(il=IL_KOAX,', N1, after=False)
if 'dict(il=IL_DEMINC,' not in s: once(' dict(il=IL_COGENG,', N2, after=False)
if 'dict(il=IL_BREAK,' not in s: once(' dict(il=IL_SCSARM,', N3, after=False)
open(B, "w", encoding="utf-8").write(s)

M = "i18n_map.py"; t = open(M, encoding="utf-8").read()
for f, en in (("polimiyalji-romatika.html", "polymyalgia-rheumatica.html"), ("diz-bursiti.html", "prepatellar-bursitis.html"), ("ampute-rehabilitasyonu.html", "lower-limb-amputation-rehabilitation.html"), ("kol-bukme-testi.html", "arm-curl-test.html"), ("baston-yurutec-ayari.html", "cane-walker-height.html")):
    if f'"{f}":' not in t:
        a = '    "uc-kapi.html": "three-doors.html",\n'; assert t.count(a) == 1; t = t.replace(a, a + f'    "{f}": "{en}",\n')
open(M, "w", encoding="utf-8").write(t)
G = "agac_part.py"; g = open(G, encoding="utf-8").read()
for a, b in (('Üçünde de yükü ayarlamak ve kademeli güçlendirme egzersizleri tedavinin merkezindedir.",', 'Üçünde de yükü ayarlamak ve kademeli güçlendirme egzersizleri tedavinin merkezindedir. Diz kapağının tam önünde, derinin hemen altındaki yumuşak şişlik ise kesecik iltihabını (bursit) düşündürür; kızarık, sıcak ya da ateşle birlikteyse aynı gün hekime başvurun.",'),
  ('("kosucu-dizi.html", "Koşucu dizi")]', '("kosucu-dizi.html", "Koşucu dizi"), ("diz-bursiti.html", "Diz kapağı bursiti")]')):
    if b not in g: assert g.count(a) == 1, (g.count(a), a); g = g.replace(a, b)
open(G, "w", encoding="utf-8").write(g)
print("reg_aralik7 tamam")
