# -*- coding: utf-8 -*-
"""15 Aralık 2026 turu: Torasik çıkış (cond76, omuz), Tarsal tünel (cond77, ayak), Dirsek bursiti (cond78, omuz), Astımda egzersiz (cond79, REHAB),
Uzun yolculuk (self17), Robotik rehabilitasyon özel haber sayfası (robot_part) + 2 haber. python3 reg_aralik3.py (idempotent)."""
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
for p, prev in (("cond76_part.py", "self16_part.py"), ("cond77_part.py", "cond76_part.py"), ("cond78_part.py", "cond77_part.py"), ("cond79_part.py", "cond78_part.py"), ("self17_part.py", "cond79_part.py"), ("robot_part.py", "self17_part.py")):
    if f'"{p}"' not in s: once(f'"{prev}", ', f'"{p}", ')

def th(x): return '<svg viewBox="0 0 320 150" aria-hidden="true">' + x + '</svg>'
BODY = 'fill="none" stroke="#8fa476" stroke-linecap="round" stroke-linejoin="round"'
TH = {
 "TOS": th(f'<circle cx="130" cy="28" r="15" fill="#8fa476"/><path d="M130 46 V66 M130 66 C104 70 84 78 74 94 V134 M130 66 C158 70 186 76 200 92 L236 134" {BODY} stroke-width="9"/><path d="M134 74 L196 84" fill="none" stroke="#ece5cf" stroke-opacity=".7" stroke-width="5" stroke-linecap="round"/><path d="M132 52 C150 78 176 90 196 102 L232 142" fill="none" stroke="#e2ab47" stroke-width="3" stroke-dasharray="6 5"/><circle cx="162" cy="84" r="15" fill="rgba(226,171,71,.25)" stroke="#e2ab47" stroke-width="3"/>'),
 "TTS": th(f'<path d="M130 8 V78 C130 96 108 104 108 122 C108 136 120 140 134 140 H232 C248 140 250 126 238 120 C214 108 186 100 176 78 V8" {BODY} stroke-width="7"/><path d="M152 12 C152 60 138 78 142 100 C146 118 190 126 222 130" fill="none" stroke="#e2ab47" stroke-width="3" stroke-dasharray="6 5"/><circle cx="143" cy="92" r="14" fill="rgba(226,171,71,.25)" stroke="#e2ab47" stroke-width="3"/><path d="M118 80 L172 106" stroke="#ece5cf" stroke-opacity=".6" stroke-width="5" stroke-linecap="round"/>'),
 "OB": th(f'<path d="M78 26 L150 108 L246 62" {BODY} stroke-width="20"/><path d="M78 26 L150 108 L246 62" fill="none" stroke="rgba(236,229,207,.4)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><ellipse cx="146" cy="126" rx="22" ry="14" fill="rgba(226,171,71,.55)" stroke="#e2ab47" stroke-width="3"/>'),
 "AS": th(f'<circle cx="96" cy="30" r="13" fill="#8fa476"/><path d="M96 46 V88 M96 56 L72 74 L84 88 M96 56 L120 70 L134 60 M96 88 L78 112 L60 118 M96 88 L114 110 L112 138" {BODY} stroke-width="8"/><path d="M214 26 V62 M214 62 C206 62 200 50 192 50 C176 52 168 84 170 114 C172 126 198 122 204 108 V70 M214 62 C222 62 228 50 236 50 C252 52 260 84 258 114 C256 126 230 122 224 108 V70" fill="none" stroke="#d8b25e" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M142 34 H160 M146 46 H164" stroke="#8fb3c4" stroke-width="3" stroke-linecap="round"/>'),
 "YOL": th(f'<path d="M50 138 H270" stroke="rgba(236,229,207,.3)" stroke-width="3" stroke-linecap="round"/><path d="M112 40 L122 108 H176 M124 108 V136 M172 108 V136" fill="none" stroke="rgba(236,229,207,.55)" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="136" cy="32" r="13" fill="#8fa476"/><path d="M138 48 L146 96 H188 L196 132 L212 126 M142 62 L166 80 L184 76" {BODY} stroke-width="8"/><path d="M220 112 A18 18 0 0 1 222 136" fill="none" stroke="#e2ab47" stroke-width="3" stroke-linecap="round"/><rect x="222" y="26" width="40" height="52" rx="16" fill="none" stroke="#d8b25e" stroke-width="4"/><path d="M228 58 C238 50 246 64 256 54" fill="none" stroke="#8fb3c4" stroke-width="3" stroke-linecap="round"/>'),
}
CARDS = [
 ("C_TOS", "TH_TOS", "TOS", "C_SNB = KC(", "torasik-cikis-sendromu.html", "Hastalık rehberi", "Torasik çıkış sendromu", "Boyunla omuz arasındaki dar geçitte sinir ya da damar sıkışması: boyun fıtığından farkı, tanı, beş egzersiz ve acil belirtiler."),
 ("C_TTS", "TH_TTS", "TTS", "C_SNB = KC(", "tarsal-tunel-sendromu.html", "Hastalık rehberi", "Tarsal tünel sendromu", "Ayak tabanında yanma ve uyuşma: topuk dikeni ve diyabetik nöropatiden farkı, tedavi ve evde beş egzersiz."),
 ("C_OB", "TH_OB", "OB", "C_SNB = KC(", "dirsek-bursiti.html", "Hastalık rehberi", "Dirsek bursiti", "Dirsek ucunda yumuşak bir şişlik: neden olur, mikroplu olanı nasıl fark edersiniz, evde bakım ve dört nazik hareket."),
 ("C_AST", "TH_AST", "AS", "C_SNB = KC(", "astim-egzersiz.html", "Rehabilitasyon rehberi", "Astımda egzersiz ve nefes", "Astımla güvenle hareket etmek: uzun ısınma, soğuk hava, nefes egzersizlerinin gerçek yararı ve atakta ne yapılacağı."),
 ("C_YOL", "TH_YOL", "YOL", "C_GC = KC(", "uzun-yolculuk.html", "Kendine iyi bak", "Uzun yolculukta hareket", "Uçak, otobüs ya da araba: sürenizi seçin, ne zaman kıpırdanıp ne zaman mola vereceğinizi görün; koltukta beş hareket ve pıhtı belirtileri."),
]
for c, t, k, a, href, kind, title, text in CARDS:
    if f"{c} = KC(" not in s:
        i = s.index("\n", s.index(a)) + 1
        s = s[:i] + f"{t} = '''{TH[k]}'''\n{c} = KC(\"{href}\", {t}, \"{kind}\", \"{title}\", \"{text}\")\n" + s[i:]
    once("TOPICS = {\n", f'    "{href}": ("{kind}", "{title}"),\n')
    add_set("SELF_PAGES" if c == "C_YOL" else "KOSE_PAGES", href)
once("TOPICS = {\n", '    "robotik-rehabilitasyon.html": ("Bilim gündemi", "Robotik rehabilitasyon: dünya turu"),\n')
add_set("NEWS_PAGES", "robotik-rehabilitasyon.html")
for a, b in (('(C_CU, "omuz"), ', '(C_TOS, "omuz"), '), ('(C_GOLF, "omuz")', ', (C_OB, "omuz")'), ('(C_HV, "ayak"), ', '(C_TTS, "ayak"), ')):
    if b.strip(", ") not in s: once(a, b)
if "C_AST]" not in s and "C_AST," not in s: 
    assert s.count("C_LYMPH, C_COPD, ") == 1; s = s.replace("C_LYMPH, C_COPD, ", "C_LYMPH, C_COPD, C_AST, ")
if "C_YOL," not in s:
    assert s.count("C_GC, C_KIS, ") == 1; s = s.replace("C_GC, C_KIS, ", "C_GC, C_YOL, C_KIS, ")
if '["uzun-yolculuk.html"' not in s: s = s.replace('("Günlük hayat için", ["kisin-hareket.html"', '("Günlük hayat için", ["uzun-yolculuk.html", "kisin-hareket.html"', 1)
for h, n in (("torasik-cikis-sendromu.html", "Torasik çıkış"), ("tarsal-tunel-sendromu.html", "Tarsal tünel"), ("dirsek-bursiti.html", "Dirsek bursiti"), ("astim-egzersiz.html", "Astım"), ("uzun-yolculuk.html", "Uzun yolculuk")):
    once("PILL = {\n", f'    "{h}": "{n}",\n')
REL = {"torasik-cikis-sendromu.html": ["boyun-fitigi.html", "kubital-tunel-sendromu.html", "karpal-tunel-sendromu.html", "boyun-agrisi.html"],
 "tarsal-tunel-sendromu.html": ["topuk-dikeni.html", "diyabetik-noropati.html", "morton-noromasi.html", "duztabanlik.html"],
 "dirsek-bursiti.html": ["tenisci-dirsegi.html", "golfcu-dirsegi.html", "kubital-tunel-sendromu.html"],
 "astim-egzersiz.html": ["koah.html", "kisin-hareket.html", "hareket.html"],
 "uzun-yolculuk.html": ["mola-zamanlayicisi.html", "masa-basi.html", "oturma-suresi.html"],
 "robotik-rehabilitasyon.html": ["yenilikler.html", "inme-rehabilitasyonu.html", "omurilik-yaralanmasi.html"]}
for f, l in REL.items():
    if f'    "{f}": [' not in s: once("RELATED = {\n", f'    "{f}": [' + ", ".join(f'"{x}"' for x in l) + "],\n")
for f, x in (("boyun-fitigi.html", "torasik-cikis-sendromu.html"), ("kubital-tunel-sendromu.html", "torasik-cikis-sendromu.html"), ("topuk-dikeni.html", "tarsal-tunel-sendromu.html"), ("diyabetik-noropati.html", "tarsal-tunel-sendromu.html"), ("golfcu-dirsegi.html", "dirsek-bursiti.html"), ("koah.html", "astim-egzersiz.html"), ("mola-zamanlayicisi.html", "uzun-yolculuk.html"), ("inme-rehabilitasyonu.html", "robotik-rehabilitasyon.html"), ("omurilik-yaralanmasi.html", "robotik-rehabilitasyon.html")):
    m = re.search(rf'^    "{re.escape(f)}": \[([^\]]*)\]', s, re.M); assert m, f
    if f'"{x}"' not in m.group(1): s = s[:m.end() - 1] + f', "{x}"' + s[m.end() - 1:]

# ---- haberler
IL = """IL_ROBO = '''<svg viewBox="0 0 320 180" aria-hidden="true"><rect width="320" height="180" fill="#223020"/>
<path d="M60 158 H260" stroke="rgba(236,229,207,.3)" stroke-width="4" stroke-linecap="round"/>
<circle cx="250" cy="52" r="30" fill="none" stroke="#8fa476" stroke-width="3"/><path d="M220 52 H280 M250 22 C236 40 236 64 250 82 M250 22 C264 40 264 64 250 82" fill="none" stroke="#8fa476" stroke-width="2"/>
<circle cx="140" cy="34" r="12" fill="#ece5cf"/><path d="M140 50 V96" stroke="#ece5cf" stroke-width="11" stroke-linecap="round"/>
<path d="M140 60 L118 80 L108 72 M140 60 L164 78 L178 70" fill="none" stroke="#ece5cf" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M140 98 L122 126 L104 152 M140 98 L162 122 L164 154" fill="none" stroke="#ece5cf" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M150 98 L172 122 L174 154 M130 98 L112 122 L94 148" fill="none" stroke="#d8b25e" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="126" y="90" width="28" height="13" rx="6" fill="#d8b25e"/><circle cx="172" cy="122" r="6" fill="#e2ab47"/><circle cx="112" cy="122" r="6" fill="#e2ab47"/></svg>'''
IL_SCSARM = '''<svg viewBox="0 0 320 180" aria-hidden="true"><rect width="320" height="180" fill="#223020"/>
<g fill="#8fa476"><rect x="88" y="24" width="34" height="18" rx="6"/><rect x="86" y="48" width="38" height="18" rx="6"/><rect x="86" y="72" width="38" height="18" rx="6"/><rect x="86" y="96" width="38" height="18" rx="6"/><rect x="88" y="120" width="34" height="18" rx="6"/></g>
<path d="M134 22 V142" stroke="#ece5cf" stroke-opacity=".75" stroke-width="6" stroke-linecap="round"/>
<path d="M146 40 V104 C146 130 160 152 188 156" fill="none" stroke="#d8b25e" stroke-width="3"/><g fill="#e2ab47"><rect x="142" y="42" width="8" height="10" rx="2"/><rect x="142" y="60" width="8" height="10" rx="2"/><rect x="142" y="78" width="8" height="10" rx="2"/></g>
<path d="M160 46 C172 52 172 66 160 72 M168 38 C186 48 186 72 168 82" fill="none" stroke="#e2ab47" stroke-width="3" stroke-linecap="round"/>
<path d="M204 58 L244 92 L284 62" fill="none" stroke="#ece5cf" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/><circle cx="290" cy="56" r="10" fill="#ece5cf"/></svg>'''
"""
if "IL_ROBO = " not in s: once("NEWS = [\n", IL, after=False)
CARD = ''' dict(il=IL_ROBO, g="tani", cat="Robotik rehabilitasyon", date="Aralık 2026",
      title="Robotik rehabilitasyonda dünya turu: Türkiye'den Güney Kore'ye neler oluyor?",
      text="Yürüme robotları ve giyilebilir dış iskeletler Türkiye'de ve dünyada yayılıyor. Türkiye'de SGK belirli tanılarda ve sağlık kurulu raporuyla yılda en fazla 30 seansı karşılıyor. ABD'de Ağustos 2026'da kendi kendine dengede duran ilk kişisel dış iskelete izin verildi; Çin'de Mart 2026'da beyin sinyaliyle eldiven çalıştıran bir implant onaylandı; Güney Kore'de giyilebilir yürüme robotunun sigorta kapsamı çocuklara genişledi.",
      point="Kanıt ise daha ölçülü. 101 çalışmalık 2025 Cochrane derlemesine göre inmede fizyoterapiye eklenen robot, bağımsız yürüme olasılığını muhtemelen artırıyor, ama hız ve mesafedeki fark çok küçük. Kore ve Malezya'da yapılan 151 kişilik çalışmada ve 770 kişilik İngiltere kol robotu çalışmasında robot, diğer tedavilere üstün çıkmadı.",
      src=[("Cochrane, 2025", "https://pubmed.ncbi.nlm.nih.gov/40365867/"), ("Stroke, 2026", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12928783/"), ("Lancet (RATULS), 2019", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6620612"), ("SGK, 25 Ağustos 2022", "https://www.sgk.gov.tr/Download/DownloadFile?f=22e91f19-972d-49d7-8d48-4edc5e156798.pdf&amp;d=edd7d180-9e59-46e7-88f0-00b3ec0c068d"), ("Resmî Gazete kararı, 17 Ekim 2025", "https://www.lexpera.com.tr/resmi-gazete/metin/saglik-hizmetleri-fiyatlandirma-komisyonu-karari-13"), ("EurekAlert, 11 Ağustos 2026", "https://www.eurekalert.org/news-releases/1139637")],
      rel=("Ülke ülke gelişmeler ve kanıtlar", "robotik-rehabilitasyon.html")),
 dict(il=IL_SCSARM, g="beyin", cat="İnme", date="Haziran 2026",
      title="İnmeden yıllar sonra kol gücü: omuriliğe verilen hafif uyarım umut verdi",
      text="Pittsburgh Üniversitesi'nden araştırmacılar, inme sonrası kolunda belirgin güçsüzlük kalan yedi kişinin boyun bölgesindeki omurilik üzerine dört haftalığına ince elektrotlar yerleştirdi. 4 Haziran 2026'da Nature Medicine'de yayımlanan çalışmada, uyarım açıkken kol gücü ortalama %32 daha yüksekti ve kas sertliği yedi kişinin hepsinde azaldı. Uyarım kapatılınca hareket becerisi geriledi; çalışmanın ön baskısına göre dördüncü haftada yine de başlangıç düzeyinin biraz üzerindeydi.",
      point="Bu, yöntemin uygulanabilir olup olmadığını sınayan küçük bir ilk çalışma: karşılaştırma grubu yoktu, tedavi katılımcılardan gizlenmedi ve elektrotlar dört hafta sonra çıkarıldı. Bazı araştırmacıların bu teknolojiyi geliştiren şirkette mali çıkarı var. Yöntem henüz inme tedavisi olarak sunulmuyor; ekip daha uzun süreli yeni bir çalışmaya katılımcı almaya başladı.",
      src=[("EurekAlert, 4 Haziran 2026", "https://www.eurekalert.org/news-releases/1130391"), ("UPMC, 4 Haziran 2026", "https://www.upmc.com/media/news/060426-pitt-spinal-cord-stimulation-stroke-arm-recovery"), ("Ön baskı, Ağustos 2025", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12393459"), ("Onam formu, ClinicalTrials.gov", "https://cdn.clinicaltrials.gov/large-docs/90/NCT04512690/ICF_000.pdf")],
      rel=("İnme rehabilitasyonu rehberi", "inme-rehabilitasyonu.html")),
'''
if 'dict(il=IL_ROBO,' not in s: once(' dict(il=IL_TREX, g="hareket"', CARD, after=False)
s = s.replace('<p class="meta">Son güncelleme: 11 Aralık 2026</p>', '<p class="meta">Son güncelleme: 15 Aralık 2026</p>')
open(B, "w", encoding="utf-8").write(s)

M = "i18n_map.py"; t = open(M, encoding="utf-8").read()
for f, en in (("torasik-cikis-sendromu.html", "thoracic-outlet-syndrome.html"), ("tarsal-tunel-sendromu.html", "tarsal-tunnel-syndrome.html"), ("dirsek-bursiti.html", "elbow-bursitis.html"), ("astim-egzersiz.html", "asthma-exercise.html"), ("uzun-yolculuk.html", "long-journeys.html"), ("robotik-rehabilitasyon.html", "robotic-rehabilitation.html")):
    if f'"{f}":' not in t:
        a = '    "uc-kapi.html": "three-doors.html",\n'; assert t.count(a) == 1; t = t.replace(a, a + f'    "{f}": "{en}",\n')
open(M, "w", encoding="utf-8").write(t)
S = "search_index.py"; t = open(S, encoding="utf-8").read()
t = t.replace('("yenilikler.html", "nobel-2026.html")', '("yenilikler.html", "nobel-2026.html", "robotik-rehabilitasyon.html")'); open(S, "w", encoding="utf-8").write(t)

G = "agac_part.py"; g = open(G, encoding="utf-8").read()
def gr(a, b):
    global g
    if b in g: return
    assert g.count(a) == 1, (g.count(a), a); g = g.replace(a, b)
gr('("kubital-tunel-sendromu.html", "Kübital tünel sendromu")]', '("kubital-tunel-sendromu.html", "Kübital tünel sendromu"), ("dirsek-bursiti.html", "Dirsek bursiti")]')
gr("dirseğin iç yanından geçen sinirin etkilendiğini gösterebilir.", "dirseğin iç yanından geçen sinirin etkilendiğini gösterebilir. Dirseğin ucunda yumuşak bir şişlik dirsek bursitini düşündürür; kızarıklık ve sıcaklık artıyorsa aynı gün hekime başvurun.")
gr('[("boyun-fitigi.html", "Boyun fıtığı ve sinir sıkışması", "Boyun"), ("boyun-agrisi.html"', '[("torasik-cikis-sendromu.html", "Torasik çıkış sendromu"), ("boyun-fitigi.html", "Boyun fıtığı ve sinir sıkışması", "Boyun"), ("boyun-agrisi.html"')
gr("Bu durumda boyun ağacına da bakın.", "Daha seyrek olarak sinirler ya da damarlar köprücük kemiğinin altındaki dar geçitte sıkışır (torasik çıkış sendromu); kolda birden şişme ve morarma olursa acil servise gidin. Boyun ağacına da bakın.")
gr('[("duztabanlik.html", "Düztabanlık"), ("diyabetik-noropati.html", "Diyabetik nöropati")]', '[("duztabanlik.html", "Düztabanlık"), ("diyabetik-noropati.html", "Diyabetik nöropati"), ("tarsal-tunel-sendromu.html", "Tarsal tünel sendromu")]')
open(G, "w", encoding="utf-8").write(g)

# güvenlik eki: otonom disrefleksi (RNOH, MSKTC)
C = "cond16_part.py"; c = open(C, encoding="utf-8").read()
for a, b in (("sonda torbasını ve hortumu kontrol edin; ölçebiliyorsanız", "sonda torbasını ve hortumu kontrol edin; mesanenin ya da bağırsağın dolu olup olmadığına, ciltte yara ya da baskı olup olmadığına bakın; ölçebiliyorsanız"),
             ("sondayı ve mesaneyi kontrol edin; ölçebiliyorsanız", "sondayı, mesaneyi, bağırsağı ve cildi kontrol edin; ölçebiliyorsanız")):
    if b not in c: assert c.count(a) == 1, a; c = c.replace(a, b)
open(C, "w", encoding="utf-8").write(c)
print("reg_aralik3 tamam")
