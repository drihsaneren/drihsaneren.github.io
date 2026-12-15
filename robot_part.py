# -*- coding: utf-8 -*-
# ROBOTİK REHABİLİTASYON: DÜNYA TURU (Bilim gündemi özel sayfası; 15 Aralık 2026). Kullanıcı isteği: Türkiye, ABD, Avrupa, Çin, Güney Kore.
# Nobel sayfası gibi NEWS_PAGES'te; MedicalWebPage şeması yok. Etkileşim: ülke sekmeleri (metin HTML'de). Kanıt ile haber ayrı tutulur; marka adları yalnız onay/çalışma haberinde.

ROB_CSS = """
  .rob-tabs{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0 16px}
  .rob-tabs button{all:unset;cursor:pointer;padding:10px 18px;border-radius:999px;border:1px solid var(--line-strong);color:var(--ink-soft);font-size:16px}
  .rob-tabs button:hover{border-color:var(--foil);color:var(--ink)}
  .rob-tabs button[aria-pressed="true"]{background:var(--foil);border-color:var(--foil);color:var(--ground);font-weight:600}
  .rob-tabs button:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
  .rob-p{border:1px solid var(--line);border-radius:22px;padding:clamp(18px,3vw,32px);background:rgba(18,26,16,.45)}
  .rob-p h3{font-family:var(--display);font-weight:400;font-size:clamp(23px,2.6vw,30px);line-height:1.25;margin:0 0 12px;color:var(--ink)}
  .rob-p p{margin:0 0 12px;color:var(--ink-soft);max-width:72ch}
  .rob-p p b{color:var(--ink)}
  .rob-p .iki{margin:16px 0 0;padding:12px 16px;border-left:3px solid var(--sage);background:rgba(143,164,118,.1);border-radius:0 12px 12px 0;color:var(--ink)}
  .rob-p[hidden]{display:none!important}
  .rob-fig{max-width:430px;margin:0 auto}
  .rob-fig svg{width:100%;height:auto;display:block;border-radius:18px}
  @media (prefers-reduced-motion:no-preference){.rob-leg{animation:robw 2.4s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 0}.rob-leg.o{animation-delay:-1.2s}}
  @keyframes robw{0%,100%{transform:rotate(-14deg)}50%{transform:rotate(14deg)}}
"""

ROB_SVG = '''<svg viewBox="0 0 320 240" aria-hidden="true"><rect width="320" height="240" fill="#223020"/>
<path d="M56 206 H264" stroke="rgba(236,229,207,.35)" stroke-width="5" stroke-linecap="round"/>
<path d="M78 206 V34 H196" fill="none" stroke="#8fa476" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M160 34 V70" stroke="#8fa476" stroke-width="3"/>
<path d="M146 84 L160 68 L174 84" fill="none" stroke="#8fa476" stroke-width="3"/>
<g class="rob-leg o"><path d="M160 130 L152 166 L158 200" fill="none" stroke="rgba(236,229,207,.45)" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></g>
<circle cx="160" cy="54" r="13" fill="#ece5cf"/>
<path d="M160 74 V130" stroke="#ece5cf" stroke-width="12" stroke-linecap="round"/>
<path d="M160 86 L188 112 L212 110" fill="none" stroke="#ece5cf" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M192 122 H250" stroke="#8fa476" stroke-width="5" stroke-linecap="round"/>
<rect x="148" y="122" width="24" height="14" rx="6" fill="#d8b25e"/>
<g class="rob-leg"><path d="M160 130 L166 166 L160 200" fill="none" stroke="#ece5cf" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><path d="M168 132 L175 166 L169 198" fill="none" stroke="#d8b25e" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="174" cy="166" r="6" fill="#e2ab47"/><path d="M158 202 H176" stroke="#d8b25e" stroke-width="6" stroke-linecap="round"/></g></svg>'''

ROB_FAQ = [
    ("Robotik rehabilitasyon fizyoterapistin yerini alır mı?", "Hayır. İncelenen araştırmalarda robotlar çoğunlukla fizyoterapiye ek olarak ya da onun bir bölümü olarak kullanılıyor. Kimin, hangi hedefle, ne kadar kullanacağına rehabilitasyon ekibi karar verir."),
    ("İnme geçirdim; robotla daha hızlı yürür müyüm?", "Robot desteği, fizyoterapiye eklendiğinde bağımsız yürüyebilme olasılığını muhtemelen artırıyor. Yürüme hızı ve mesafesindeki fark ise çok küçük. Sonuç inmenin üzerinden geçen süreye, yürüme düzeyinize ve programın tamamına göre değişebilir; beklentinizi ekibinizle konuşabilirsiniz."),
    ("SGK robotik rehabilitasyonu karşılıyor mu?", "Belirli tanılarda ve sağlık kurulu raporuyla karşılıyor; bir hasta için yılda en fazla 30 seans uygulanabiliyor. Kurallar değişebilir ve her merkezde uygulanmayabilir; güncel durumu hekiminize ve merkeze sorabilirsiniz."),
    ("Evde kullanılan robot giysiler var mı?", "Var, ama herkese uygun değil. ABD'de kişisel kullanım izni alan modellerde özel eğitimli bir yardımcının gözetimi isteniyor. 161 gazinin katıldığı bir çalışmada evde ve dışarıda dış iskelet kullanmak, ruhsal ve bedensel sağlık puanlarında iyileşme gösterenlerin oranını yalnızca tekerlekli sandalyeye göre artırmadı."),
    ("Riskleri neler?", "En sık cilt kızarıklığı ve yarası görülüyor; daha seyrek olarak düşme ve kırık bildirildi. İleri kemik erimesi, açık yara, ciddi eklem kısıtlılığı ya da ağır kalp-damar veya solunum hastalığı olanlar için uygun olmayabilir; bunlar önceden değerlendirilmelidir."),
]

ROB_SRC = [
    "Mehrholz J, Kugler J, Pohl M, Elsner B. " + ext("https://pubmed.ncbi.nlm.nih.gov/40365867/", "Electromechanical-assisted training for walking after stroke") + ". Cochrane Database Syst Rev. 2025;5(5):CD006185.",
    "Mehrholz J, Pohl M, Platz T, Kugler J, Elsner B. " + ext("https://www.cochrane.org/evidence/CD006876_electromechanical-assisted-training-improving-arm-function-and-disability-after-stroke", "Electromechanical and robot-assisted arm training for improving activities of daily living, arm function, and arm muscle strength after stroke") + ". Cochrane Database Syst Rev. 2018;(9):CD006876.",
    "Rodgers H, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC6620612", "Robot assisted training for the upper limb after stroke (RATULS): a multicentre randomised controlled trial") + ". Lancet. 2019;394(10192):51–62.",
    "National Institute for Health and Care Excellence (NICE). " + ext("https://www.nice.org.uk/guidance/NG236/chapter/rationale-and-impact", "Stroke rehabilitation in adults (NG236): rationale and impact") + ". Ekim 2023.",
    "Chang WH, Kim TW, Kim HS, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC12928783/", "Efficacy of wearable exoskeleton for gait recovery in patients with stroke: a multicenter randomized controlled trial") + ". Stroke. 2026;57(3):577–586 (çevrimiçi: 22 Aralık 2025).",
    "Spungen AM, Dematt EJ, Biswas K, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC11375472", "Exoskeletal-assisted walking in veterans with paralysis: a randomized clinical trial") + ". JAMA Netw Open. 2024;7(9):e2431501.",
    "Liu S, Chen F, Yin J, Wang G, Yang L. " + ext("https://search.pedro.org.au/search-results/record-detail/83992", "Comparative efficacy of robotic exoskeleton and conventional gait training in patients with spinal cord injury: a meta-analysis of randomized controlled trials") + ". J NeuroEng Rehabil. 2025;22:121.",
    "Choi JY, Kim SK, Hong J, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC11265136/", "Overground gait training with a wearable robot in children with cerebral palsy: a randomized clinical trial") + ". JAMA Netw Open. 2024;7(7):e2422625.",
    "Bessler J, Prange-Lasonder GB, Schulte RV, Schaake L, Prinsen EC, Buurke JH. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC7805916", "Occurrence and type of adverse events during the use of stationary gait robots") + ". Front Robot AI. 2020;7:557606.",
    "Tamburella F, Lorusso M, Tramontano M, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC8922901", "Overground robotic training effects on walking and secondary health conditions in individuals with spinal cord injury: systematic review") + ". J NeuroEng Rehabil. 2022;19:27.",
    ext("https://pesquisa.bvsalud.org/brasil/resource/pt/mdl-38642555", "Rehabilitation with brain-computer interface and upper limb motor function in ischemic stroke: a randomized controlled trial") + ". Med. 2024;5(6):559–569.e4.",
    "Resmî Gazete 17 Ekim 2025, 33050. " + ext("https://www.lexpera.com.tr/resmi-gazete/metin/saglik-hizmetleri-fiyatlandirma-komisyonu-karari-13", "Sağlık Hizmetleri Fiyatlandırma Komisyonu Kararı") + " (Lexpera kopyası).",
    "Sosyal Güvenlik Kurumu. " + ext("https://www.sgk.gov.tr/Download/DownloadFile?f=22e91f19-972d-49d7-8d48-4edc5e156798.pdf&amp;d=edd7d180-9e59-46e7-88f0-00b3ec0c068d", "Sağlık Uygulama Tebliği değişikliği") + ". 25 Ağustos 2022.",
    "Başakşehir Çam ve Sakura Şehir Hastanesi. " + ext("https://camsakurasehir.saglik.gov.tr/EN-1330095/block-h-physical-therapy-and-rehabilitation-hospital.html", "Fizik tedavi ve rehabilitasyon hastanesi") + ". Eylül 2025. Konya Beyhekim Eğitim ve Araştırma Hastanesi. " + ext("https://konyabeyhekimeah.saglik.gov.tr/EN-1381958/robotic-rehabilitation-unit.html", "Robotik rehabilitasyon ünitesi") + ". Kasım 2025.",
    "Ondokuz Mayıs Üniversitesi. " + ext("https://www.omu.edu.tr/en/icerik/news/omu-affiliated-rd-firm-pioneers-mobile-robotic-rehabilitation-children", "OMU-affiliated R&amp;D firm pioneers mobile robotic rehabilitation for children") + ". 25 Aralık 2025.",
    "EurekAlert. " + ext("https://www.eurekalert.org/news-releases/1139637", "US Food and Drug Administration clears first self-balancing personal exoskeleton for people with spinal cord injury") + ". 11 Ağustos 2026.",
    "Noridian Medicare. " + ext("https://med.noridianmedicare.com/web/jadme/policies/dmd-articles/2026/powered-lower-extremity-exoskeleton-correct-coding-revised", "Powered lower extremity exoskeleton: correct coding, revised") + ". 19 Kasım 2026.",
    "FEP Blue. " + ext("https://www.fepblue.org/-/media/PDFs/Medical-Policies/2026/July-2026/Medical-Policies/Remove-and-Replace/10304-Powered-Exoskeleton-for-Ambulation.pdf", "Powered exoskeleton for ambulation in patients with lower-limb disabilities") + ". Temmuz 2026.",
    "beck-aktuell. " + ext("https://www.beck-aktuell.de/heute-im-recht/rechtsprechung/sg-frankfurt-s14kr141823-querschnittsgelaehmt-krankenkasse-exoskelett-rollstuhl-behinderungsausgleich-2026-12-01", "Krankenkasse muss Kosten für Exoskelett übernehmen") + " (SG Frankfurt, S 14 KR 1418/23)" + ". 1 Aralık 2026.",
    "Xinhua / People's Daily. " + ext("https://en.people.cn/n3/2026/0314/c90000-20436044.html", "China grants world's first market approval for invasive BCI product") + ". 14 Mart 2026. Sixth Tone. " + ext("https://www.sixthtone.com/news/1018307/china-clears-first-brain-computer-implant-for-commercial-use", "China clears first brain-computer implant for commercial use") + ". Mart 2026.",
    "Edaily. " + ext("https://en.edaily.co.kr/news/eda202608035075/", "National health insurance coverage for pediatric cerebral palsy patients (wearable gait robot)") + ". 3 Ağustos 2026 (şirket duyurusuna dayalı).",
    "Hyundai Motor Group. " + ext("https://www.hyundai.com/worldwide/en/brand-journal/mobility-solution/launch", "X-ble MEX") + " (şirket kaynağı). Mobility Management. " + ext("https://mobilitymgmt.com/hyundai-exoskeleton-receives-south-korean-clearance-seeks-us-certification/", "Hyundai exoskeleton receives South Korean clearance") + ". 29 Aralık 2025.",
]

ROB_TABS = [
    ("tr", "Türkiye", "Türkiye: SGK koşullu ödüyor, yerli robotlar yolda",
     ["Kamuda da var: İstanbul Başakşehir Çam ve Sakura Şehir Hastanesi'nde yürüme ve el robotları, Konya Beyhekim Eğitim ve Araştırma Hastanesi'nde yürüme robotu kullanılıyor.",
      "<b>SGK:</b> Sağlık Uygulama Tebliği'nde belirlenen tanılarda, sağlık kurulu raporuyla karşılıyor. Bir hasta için yılda en fazla 30 seans uygulanabiliyor; Ekim 2025'te Resmî Gazete'de yayımlanan karar bu sınırı korudu.",
      "<b>Yerli geliştirme:</b> Samsun'daki Ondokuz Mayıs Üniversitesi teknoparkında bir ekip, çocuklar için hareketli bir yürüme robotu geliştiriyor. Aralık 2025'teki habere göre belgelendirme tamamlanmamış, hastalarla klinik çalışmalar da henüz başlamamıştı."],
     "Bir merkeze başvurmadan önce tanınızın kapsamda olup olmadığını, kaç seans planlandığını ve robotun yanında ne kadar birebir fizyoterapi alacağınızı sorabilirsiniz."),
    ("us", "ABD", "ABD: yeni izinler, tartışmalı ödemeler",
     ["<b>Ağustos 2026:</b> ABD Gıda ve İlaç Dairesi (FDA), omurilik yaralanması olan ve tekerlekli sandalye kullanan uygun kişiler için kendi kendine dengede duran ilk kişisel dış iskelete izin verdi. Düz zeminde ve özel eğitimli bir yardımcının gözetiminde kullanılıyor.",
      "<b>Ödeme:</b> Kamu sigortası Medicare, 2024'ten beri güçlendirilmiş bacak dış iskeletlerini ortez sınıfında değerlendiriyor. Bu, her hastada ödeme yapılacağı anlamına gelmiyor: federal çalışanlara yönelik büyük sigorta planlarından biri (FEP Blue) Temmuz 2026 politikasında aynı cihazları hâlâ “araştırma aşamasında” sayıyor.",
      "<b>Büyük bir gerçeklik sınaması:</b> 15 merkezde, felçli 161 gazinin katıldığı çalışmada tekerlekli sandalyeye ek olarak dış iskelet kullanmak, ruhsal ve bedensel sağlık puanlarında iyileşme gösterenlerin oranını artırmadı. Cihaz haftada ortalama 86 dakika kullanıldı; en sık engel yardımcı bulunamamasıydı."],
     "İzin almış olmak, herkeste işe yaradığı anlamına gelmiyor."),
    ("eu", "Avrupa", "Avrupa: 770 kişilik kol robotu çalışması ve bir mahkeme kararı",
     ["<b>İngiltere:</b> İnme sonrası kol robotunu sınayan 770 kişilik RATULS çalışmasında robot eğitimi, kol işlevini olağan bakımdan daha çok düzeltmedi. İngiltere'nin sağlık kılavuzu kurumu NICE da 2023'te kol robotlarının kol gücünü artırabildiğini, ama kol işlevini ve günlük etkinlikleri düzeltmediğini, maliyet açısından da uygun olmadığını belirtti.",
      "<b>Almanya:</b> Frankfurt'ta bir mahkeme Kasım 2026'da, felçli bir kişinin yaklaşık 125.000 avroluk dış iskeletinin sigorta tarafından karşılanmasına karar verdi. Karar henüz kesinleşmedi."],
     "RATULS ekibi, kol robotunun bu çalışmada uygulandığı biçimiyle rutin kullanımını desteklemediği sonucuna vardı."),
    ("cn", "Çin", "Çin: beyin sinyaliyle çalışan eldiven",
     ["<b>Mart 2026:</b> Çin'in ilaç ve cihaz kurumu, boyun omurilik yaralanması olan belirli yetişkinler için beyin zarının üzerine yerleştirilen (beyin dokusuna girmeyen) bir beyin-bilgisayar arayüzünü onayladı. Çinli yetkililer bunu ticari kullanım için onaylanan ilk örnek olarak tanıtıyor. Beyin sinyali, eli açıp kapatan hava basınçlı bir eldiveni çalıştırıyor; yani hareketi kas değil, eldiven yapıyor.",
      "<b>Ameliyatsız yöntem:</b> Çin'de 17 merkezde, inme geçirmiş 296 kişiyle yapılan çalışmada rehabilitasyona eklenen beyin-bilgisayar arayüzü, bir ay sonra kol hareketi puanını yaklaşık 3 puan daha fazla artırdı. Fark ölçülebilir ama küçük; uzun dönem sonucu bilinmiyor."],
     "Onaylanan implantın kontrollü bir çalışmasının yayımlandığını göremedik; sonuçları temkinle okumak gerekir."),
    ("kr", "Güney Kore", "Güney Kore: sigorta genişliyor, kanıt karışık",
     ["<b>31 Temmuz 2026:</b> Giyilebilir bir yürüme robotunun sigorta kapsamı, inmenin ilk 6 ayındaki hastalardan sonra, serebral palsi gibi bir merkezi sinir sistemi hastalığı olan ve hareket düzeyi belirli ölçütlere uyan 18 yaş ve altındakilere genişledi (şirket duyurusuna dayanan haber). Hasta ücretin yarısını ödüyor.",
      "<b>Aynı robot sınandı:</b> Kore ve Malezya'da inmenin erken dönemindeki 151 kişiyle yapılan çalışmada robotla eğitim, ana ölçütte klasik rehabilitasyondan üstün çıkmadı (bacak gücünde küçük bir üstünlük görüldü); 3. ayda iki grupta da yaklaşık dört kişiden üçü bağımsız yürüyordu.",
      "<b>Çocuklarda:</b> Serebral palsili 90 çocukla yapılan bir Kore çalışmasında giyilebilir robotla yürüme eğitimi alanlar, aynı süre klasik fizyoterapi alanlara göre kaba motor işlevde küçük ama ölçülebilir ölçüde daha fazla ilerledi.",
      "<b>Yeni cihazlar:</b> Hyundai'nin giyilebilir rehabilitasyon robotu Kasım 2025'te Kore'de tıbbi cihaz onayı aldı (şirket duyurusu)."],
     "Geri ödeme kararı ile bilimsel üstünlük aynı şey değil."),
]
ROB_BTNS = "\n".join(f'        <button type="button" data-k="{k}" aria-pressed="{"true" if i == 0 else "false"}" aria-controls="rob-{k}">{t}</button>' for i, (k, t, *_x) in enumerate(ROB_TABS))
ROB_PANELS = "\n".join(f'''      <div class="rob-p" id="rob-{k}"{"" if i == 0 else " hidden"}>
        <h3>{h}</h3>
{chr(10).join(f"        <p>{p}</p>" for p in ps)}
        <p class="iki">{e}</p>
      </div>''' for i, (k, _t, h, ps, e) in enumerate(ROB_TABS))

ROB_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="yenilikler.html">{BACK}Bilim gündemi</a>
    <p class="eyebrow">Bilim gündemi</p>
    <h1>Robotik rehabilitasyon: dünya turu</h1>
    <p class="lede">Yürüten robotlar, kolu çalıştıran cihazlar, giyilen dış iskeletler, beyin sinyaliyle kapanan eldivenler… Robotik rehabilitasyon Türkiye'de ve dünyada hızla yayılıyor. Peki gerçekten işe yarıyor mu, sınırları neler? Türkiye'den Güney Kore'ye kısa bir tur attım; haberleri kanıttan ayırarak anlatıyorum.</p>
    <p class="meta">Son güncelleme: 15 Aralık 2026 · Yaklaşık 7 dakikalık okuma</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>101 çalışma</b><span>İnmede robot destekli yürüme eğitimini inceleyen 2025 Cochrane derlemesi; 4.224 kişi</span></div>
        <div class="stat"><b>Küçük fark</b><span>Yürüme hızında saniyede 5 santimetre, 6 dakikada 11 metre</span></div>
        <div class="stat"><b>770 kişi</b><span>Kol robotunun olağan bakıma üstün çıkmadığı İngiltere çalışması (2019)</span></div>
        <div class="stat"><b>30 seans</b><span>SGK'nın bir hasta için yılda karşıladığı üst sınır; rapor ve tanı koşuluyla</span></div>
      </div>
    </div>
  </section>

  <section id="nedir">
    <div class="wrap two">
      <div>
        <h2>Robot rehabilitasyonda ne yapar?</h2>
        <p class="soft">Robot, hareketi sizin yerinize yapmaktan çok, çok sayıda ve düzenli tekrar yapabilmenize yardım eder. Ağırlığınızın bir bölümünü taşır, eksik kalan hareketi tamamlar ve yaptığınızı ölçer.</p>
        <ul class="dots">
          <li><b>Yürüme robotları:</b> Koşu bandı üzerinde, askıyla desteklenen kişinin bacaklarını yürüme düzeninde hareket ettirir.</li>
          <li><b>Giyilebilir dış iskeletler:</b> Kalça ve dizdeki motorlarla zeminde yürümeye yardım eder.</li>
          <li><b>Kol ve el robotları:</b> Uzanma ve kavrama hareketlerini tekrar ettirir.</li>
          <li><b>Beyin-bilgisayar arayüzleri:</b> Hareket etme niyetini beyin sinyalinden okuyup bir cihazı çalıştırır.</li>
        </ul>
      </div>
      <figure class="rob-fig">{ROB_SVG}</figure>
    </div>
  </section>

  <section id="kanit">
    <div class="wrap">
      <p class="eyebrow">Kanıt</p>
      <h2>Bilim ne diyor?</h2>
      <div class="kinds">
        <div class="kind"><h3>İnmede yürüme</h3><dl><dt>Umut veren kısım</dt><dd>Fizyoterapiye eklenen robot eğitimi, tedavi sonunda bağımsız yürüyebilme olasılığını muhtemelen artırıyor.</dd><dt>Sınırı</dt><dd>Hız ve mesafedeki fark çok küçük ve tedavi bittikten sonra muhtemelen kalmıyor; bağımsız yürümedeki yararın sürüp sürmediği belirsiz.</dd></dl></div>
        <div class="kind"><h3>İnmede kol</h3><dl><dt>Karışık</dt><dd>2018 Cochrane derlemesi kol işlevinde ve güçte küçük-orta bir iyileşme buldu. Bir yıl sonra yayımlanan 770 kişilik RATULS çalışmasında ise robot olağan bakıma üstün çıkmadı.</dd></dl></div>
        <div class="kind"><h3>Omurilik yaralanması</h3><dl><dt>Karışık</dt><dd>15 çalışma ve 579 kişiyi kapsayan 2025 derlemesinde dış iskelet, yürüme hızı ve mesafesinde klasik eğitimden üstün değildi; denge ve bacak kuvvetinde ek kazanç görüldü.</dd></dl></div>
        <div class="kind"><h3>Serebral palsi</h3><dl><dt>Küçük kazanç</dt><dd>90 çocuklu bir çalışmada robotla yürüme eğitimi alanlar, aynı süre klasik fizyoterapi alanlara göre kaba motor işlevde biraz daha fazla ilerledi.</dd></dl></div>
      </div>
      <div class="callout"><p><b>Özetle:</b> Robot sihirli değil; bazı durumlarda fizyoterapinin yanında işe yarayabilen bir araç. “Robot var mı?” sorusundan önce “Benim hedefim ne ve bu cihaz ona nasıl yardım edecek?” sorusu geliyor.</p></div>
    </div>
  </section>

  <section id="dunya">
    <div class="wrap">
      <p class="eyebrow">Dünya turu</p>
      <h2>Hangi ülkede neler oluyor?</h2>
      <div class="rob-tabs" role="group" aria-label="Ülke seçin">
{ROB_BTNS}
      </div>
{ROB_PANELS}
    </div>
  </section>

  <section id="guvenlik">
    <div class="wrap two">
      <div>
        <h2>Güvenli mi?</h2>
        <p class="soft">Sabit yürüme robotlarını inceleyen 50 çalışmanın derlemesinde en sık yan etki ciltte ve yumuşak dokuda görülen sorunlardı; bir kemik kırığı bildirildi. Omurilik yaralanmasında dış iskeletleri inceleyen 41 çalışmalık derlemede de en sık cilt sorunları, daha seyrek olarak düşme ve kırık bildirildi; ancak 17 çalışma yan etki olup olmadığını hiç belirtmemişti. Bu yüzden gerçek sıklık tam bilinmiyor.</p>
      </div>
      <div>
        <h2>Merkeze sorabileceğiniz sorular</h2>
        <ul class="dots">
          <li>Bu cihaz benim hangi hedefime yardım edecek; ilerlemeyi neyle ölçeceğiz?</li>
          <li>Robotun dışında birebir fizyoterapi ne kadar olacak?</li>
          <li>Kemik yoğunluğum, cildim, tansiyonum ve eklem hareketlerim uygun mu?</li>
          <li>Kaç seans planlıyorsunuz, yarar görmezsem ne zaman değiştireceğiz?</li>
          <li>SGK kapsamında mıyım, ek ücret var mı?</li>
        </ul>
      </div>
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(ROB_FAQ)}
      <p class="soft" style="margin-top:18px">Evde yapabilecekleriniz için <a href="inme-rehabilitasyonu.html">inme rehabilitasyonu</a>, <a href="omurilik-yaralanmasi.html">omurilik yaralanması</a> ve <a href="multipl-skleroz.html">MS'te egzersiz</a> rehberlerine bakabilirsiniz.</p>
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(ROB_SRC)}
      <div class="note" style="margin-top:22px">Bu sayfa bilgilendirme amaçlıdır; herhangi bir cihazı, merkezi ya da markayı önermez. Çizim temsilidir.</div>
    </div>
  </section>
</main>'''

ROB_JS = """<script>
(function(){
  var b = [].slice.call(document.querySelectorAll('.rob-tabs button'));
  b.forEach(function(x){ x.addEventListener('click', function(){
    b.forEach(function(y){ var on = y === x; y.setAttribute('aria-pressed', on ? 'true' : 'false');
      document.getElementById('rob-' + y.getAttribute('data-k')).hidden = !on; }); }); });
})();
</script>
"""

page("robotik-rehabilitasyon.html", "Robotik Rehabilitasyon: Dünya Turu",
     "Robotik rehabilitasyon işe yarıyor mu? Türkiye, ABD, Avrupa, Çin ve Güney Kore'deki son gelişmeler, araştırmaların gösterdikleri, SGK koşulları ve güvenlik.",
     "robotik-rehabilitasyon.html", NECK_CSS + ROB_CSS, ROB_BODY, ROB_JS,
     seo_title="Robotik Rehabilitasyon: Türkiye ve Dünyadaki Son Gelişmeler | İhsan Eren")
