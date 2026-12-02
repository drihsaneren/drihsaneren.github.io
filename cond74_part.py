# -*- coding: utf-8 -*-
# STRES, BOYUN VE BEL AĞRISI (Hastalık rehberi; bölge: bel + boyun; 1 Aralık 2026).
# Kullanıcı isteği: "boyun ağrısı ve stres üzerine, bel ağrısı ve stres üzerine ayrı ayrı ve birlikte, kategorize".
# Görünmez Çanta (canta_part.py) bu rehberin "uygulama" tarafıdır; ikisi birbirine bağlantı verir.

SNB_FAQ = [
    ("Ağrım psikolojik mi?", "Hayır. Ağrı her zaman gerçektir. Stres, ağrıyı etkileyen birçok etkenden yalnızca biridir; ağrının “kafada” olduğu anlamına gelmez. Her ağrı beyinde ve sinir sisteminde işlenir; stres de bu işleyişi etkileyebilir."),
    ("Stres geçince ağrı da geçer mi?", "Bazen azalır, ama tek başına yetmeyebilir. Ağrı uzun sürdüyse hareket azalmış, kaslar zayıflamış ve uyku bozulmuş olabilir. Bu yüzden stresle birlikte hareket ve uyku da ele alınmalıdır."),
    ("Psikolojik destek önerilmesi “ağrın hayali” demek mi?", "Hayır. Uzun süren ağrıda düşünceler, duygular ve davranışlar ağrının seyrini etkileyebilir; bunları ele almak, ağrıyı gerçek kabul eden bir yaklaşımdır. Örneğin RESTORE çalışmasında bu yaklaşımı fizyoterapistler, hareketle birlikte uyguladı."),
    ("Boynum ve belim aynı anda ağrıyor; bu ciddi bir şey mi?", "Çoğu zaman değil. Ancak ağrı bedenin birçok yerine yayılıyorsa, yorgunluk ve dinlendirmeyen uyku eşlik ediyorsa ya da aşağıdaki uyarı işaretlerinden biri varsa hekiminize başvurun."),
    ("Nereden başlamalıyım?", "Düzenli yapabileceğiniz küçük bir adımla. Bu sayfadaki altı egzersiz ya da Görünmez Çanta'daki 6 dakikalık seans iyi bir başlangıç olabilir. Ağrı belirgin artarsa hareketi küçültün; geçmeyen ya da artan ağrıda bir fizyoterapiste ya da hekime danışın."),
]

SNB_SRC = [
    "Luedtke K, Mehnert J, May A. " + ext("https://doi.org/10.1186/s10194-018-0851-5", "Altered muscle activity during rest and during mental or physical activity is not a trait symptom of migraine – a neck muscle EMG study") + ". J Headache Pain. 2018;19:26.",
    "Wijsman J, Grundlehner B, Penders J, Hermens H. " + ext("https://research.utwente.nl/en/publications/trapezius-muscle-emg-as-predictor-of-mental-stress-2/", "Trapezius muscle EMG as predictor of mental stress") + ". Wireless Health 2010. ACM; 2010:155–163.",
    "Kim R, Wiest C, Clark K, Cook C, Horn M. " + ext("https://scholars.duke.edu/individual/pub1288335", "Identifying risk factors for first-episode neck pain: a systematic review") + ". Musculoskelet Sci Pract. 2018.",
    "Kazeminasab S, Nejadghaderi SA, Amiri P, et al. " + ext("https://link.springer.com/10.1186/s12891-021-04957-4", "Neck pain: global epidemiology, trends and risk factors") + ". BMC Musculoskelet Disord. 2022;23:26.",
    "Chemelo VS, et al. " + ext("https://www.frontiersin.org/articles/10.3389/fneur.2020.590779", "Is there association between stress and bruxism? A systematic review and meta-analysis") + ". Front Neurol. 2020;11:590779.",
    "NHS. " + ext("https://www.nhs.uk/conditions/tension-headaches/", "Tension headaches") + ".",
    "The Migraine Trust. " + ext("https://migrainetrust.org/understand-migraine/types-of-migraine/other-headache-disorders/tension-type-headache/", "Tension-type headache") + ".",
    "Pincus T, Burton AK, Vogel S, Field AP. " + ext("https://eprints.hud.ac.uk/id/eprint/2080/", "A systematic review of psychological factors as predictors of chronicity/disability in prospective cohorts of low back pain") + ". Spine. 2002;27(5):E109–E120.",
    "Vinstrup J, Jakobsen MD, Andersen LL. " + ext("https://www.frontiersin.org/articles/10.3389/fpubh.2020.00297/full", "Perceived stress and low-back pain among healthcare workers: a multi-center prospective cohort study") + ". Front Public Health. 2020;8:297.",
    "Jahn A, Andersen JH, Seidler A, Christiansen DH, Dalbøge A. " + ext("https://www.sjweh.fi/article/4165", "Occupational psychosocial exposures and chronic low-back pain: a systematic review and meta-analysis") + ". Scand J Work Environ Health. 2024;50(5):329–340.",
    "Alhowimel A, AlOtaibi M, Radford K, Coulson N. " + ext("https://doi.org/10.1177/2050312118757387", "Psychosocial factors associated with change in pain and disability outcomes in chronic low back pain patients treated by physiotherapist: a systematic review") + ". SAGE Open Med. 2018;6.",
    "Finan PH, Goodin BR, Smith MT. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC4046588", "The association of sleep and pain: an update and a path forward") + ". J Pain. 2013;14(12):1539–1552.",
    "Fitzcharles M-A, Cohen SP, Clauw DJ, Littlejohn G, Usui C, Häuser W. " + ext("https://www.iasp-pain.org/papers/170975-nociplastic-pain-towards-understanding-prevalent-pain-conditions", "Nociplastic pain: towards an understanding of prevalent pain conditions") + ". Lancet. 2021;397(10289):2098–2110.",
    "Ablin JN. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC11476668", "Nociplastic pain: a critical paradigm for multidisciplinary recognition and management") + ". J Clin Med. 2024;13(19):5741.",
    SRC_BLANPIED,
    "Corp N, Mansell G, Stynes S, et al. " + ext("https://publications.aston.ac.uk/id/eprint/42010/1/ejp.1679.pdf", "Evidence-based treatment recommendations for neck and low back pain across Europe: a systematic review of guidelines") + ". Eur J Pain. 2021;25(2):275-295.",
    "Hayden JA, Ellis J, Ogilvie R, Malmivaara A, van Tulder MW. " + ext("https://www.cochranelibrary.com/cdsr/doi/10.1002/14651858.CD009790.pub2/full", "Exercise therapy for chronic low back pain") + ". Cochrane Database Syst Rev. 2021;9:CD009790.",
    "Watson JA, Ryan CG, Cooper L, et al. " + ext("https://research.tees.ac.uk/en/publications/pain-neuroscience-education-for-adults-with-chronic-musculoskelet/", "Pain neuroscience education for adults with chronic musculoskeletal pain: a mixed-methods systematic review and meta-analysis") + ". J Pain. 2019;20(10):1140.e1–1140.e22.",
    "Qaseem A, et al. " + ext("https://www.aafp.org/pubs/afp/issues/2017/0915/p407.html", "Noninvasive treatments for acute, subacute, and chronic low back pain: a clinical practice guideline from the American College of Physicians") + ". Ann Intern Med. 2017. Özet: American Family Physician.",
    "Guideline Central. " + ext("https://www.guidelinecentral.com/insights/aug-2026-nice-lowbackpainsciaticaover16-guideline-spotlight/", "Aug 2026 NICE guideline spotlight: low back pain and sciatica in over 16s") + ". NICE NG59 Temmuz 2026 güncellemesinin özeti.",
    "Cherkin DC, Sherman KJ, Balderson BH, et al. " + ext("https://read.qxmd.com/read/27002445/effect-of-mindfulness-based-stress-reduction-vs-cognitive-behavioral-therapy-or-usual-care-on-back-pain-and-functional-limitations-in-adults-with-chronic-low-back-pain-a-randomized-clinical-trial", "Effect of mindfulness-based stress reduction vs cognitive behavioral therapy or usual care on back pain and functional limitations in adults with chronic low back pain: a randomized clinical trial") + ". JAMA. 2016;315(12):1240–1249.",
    "Kent P, Haines T, O'Sullivan P, et al. " + ext("https://spiral.imperial.ac.uk/entities/publication/4a72d11b-ed81-46fb-8db8-2adfd10edc0a", "Cognitive functional therapy with or without movement sensor biofeedback versus usual care for chronic, disabling low back pain (RESTORE): a randomised, controlled, three-arm, parallel group, phase 3, clinical trial") + ". Lancet. 2023;401(10391):1866–1877.",
    "Hancock M, et al. RESTORE çalışmasının 3 yıllık izlemi. Lancet Rheumatol. 5 Ağustos 2025. Özet: " + ext("https://www.eurekalert.org/news-releases/1093733", "Macquarie Üniversitesi basın bülteni (EurekAlert)") + ".",
    "Ashar YK, Gordon A, Schubiner H, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC8482298", "Effect of pain reprocessing therapy vs placebo and usual care for patients with chronic back pain: a randomized clinical trial") + ". JAMA Psychiatry. 2022;79(1):13–23.",
    "Muhammad Khir S, Wan Mohd Yunus WMA, Mahmud N, et al. " + ext("https://dovepress.com/efficacy-of-progressive-muscle-relaxation-in-adults-for-stress-anxiety-peer-reviewed-fulltext-article-PRBM", "Efficacy of progressive muscle relaxation in adults for stress, anxiety, and depression: a systematic review") + ". Psychol Res Behav Manag. 2024;17:345–365.",
    "Balban MY, Neri E, Kogon MM, et al. " + ext("https://www.cell.com/cell-reports-medicine/fulltext/S2666-3791(22)00474-8", "Brief structured respiration practices enhance mood and reduce physiological arousal") + ". Cell Rep Med. 2023;4(1):100895.",
]

SNB_CSS = """
  .snb-loop{display:grid;grid-template-columns:minmax(0,300px) minmax(0,1fr);gap:clamp(18px,4vw,44px);align-items:center;margin-top:8px}
  @media (max-width:760px){.snb-loop{grid-template-columns:1fr}}
  .snb-loop svg{width:100%;max-width:300px;height:auto;display:block;margin:0 auto;overflow:visible}
  .snb-loop .ring{fill:none;stroke:rgba(236,229,207,.22);stroke-width:2;stroke-dasharray:3 6}
  .snb-loop .ar{fill:none;stroke:#d8b25e;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
  .snb-loop .nd{fill:var(--ground-2);stroke:#8fa476;stroke-width:3}
  .snb-loop .cn{fill:rgba(143,179,196,.25);stroke:#8fb3c4;stroke-width:2.5}
  .snb-loop .num{fill:#ece5cf;font:600 20px var(--display,serif);text-anchor:middle;dominant-baseline:central}
  .snb-loop .dot{fill:#d8b25e;opacity:0}
  @media (prefers-reduced-motion:no-preference){.snb-loop .dot{opacity:1;animation:snbm 9s linear infinite;offset-path:path("M150 40 A110 110 0 1 1 149.9 40")}}
  @keyframes snbm{to{offset-distance:100%}}
  .snb-tag{display:inline-block;font-size:11.5px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;color:var(--muted);margin-top:4px}
"""

# Stres döngüsü çizimi: dört düğüm (1–4 numaralı; açıklamalar yanda HTML'de), ortada stres
SNB_LOOP = '''<svg viewBox="0 0 300 300" role="img" aria-labelledby="snb-l-t"><title id="snb-l-t">Stresin boyna ve bele yansıdığı dört yol: kas gerginliği, uyku, ağrı alarmının duyarlılaşması, korku ve kaçınma; dördü de birbirini besleyen bir döngü oluşturur.</title>
  <circle class="ring" cx="150" cy="150" r="110"/>
  <path class="ar" d="M196 52 Q236 74 248 112"/><path class="ar" d="M243 104 L248 112 L239 112"/>
  <path class="ar" d="M248 188 Q236 226 196 248"/><path class="ar" d="M204 248 L196 248 L200 240"/>
  <path class="ar" d="M104 248 Q64 226 52 188"/><path class="ar" d="M57 196 L52 188 L61 188"/>
  <path class="ar" d="M52 112 Q64 74 104 52"/><path class="ar" d="M96 52 L104 52 L100 60"/>
  <circle class="cn" cx="150" cy="150" r="40"/>
  <circle class="nd" cx="150" cy="40" r="26"/><text class="num" x="150" y="40">1</text>
  <circle class="nd" cx="260" cy="150" r="26"/><text class="num" x="260" y="150">2</text>
  <circle class="nd" cx="150" cy="260" r="26"/><text class="num" x="150" y="260">3</text>
  <circle class="nd" cx="40" cy="150" r="26"/><text class="num" x="40" y="150">4</text>
  <circle class="dot" r="5" cx="0" cy="0"/>
</svg>'''

SNB_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Hastalık rehberi</p>
    <h1>Stres, boyun ve bel ağrısı</h1>
    <p class="lede">Boyun ve bel ağrısı en sık görülen ağrılar arasında; stres de sık sık bu ağrılara eşlik eder. Stres tek başına ağrının nedeni değildir ve ağrınız gerçektir. Ama stres kaslardaki gerginliği, uykuyu ve sinir sisteminin ağrıya duyarlılığını etkileyerek ağrıyı ağırlaştırabilir ve uzatabilir. Bu rehberde stresin boyna ve bele ayrı ayrı nasıl yansıyabildiğini, ikisinin ortak yolunu, araştırmaların ne bulduğunu ve neyin işe yaradığını anlatıyoruz.</p>
    <p class="meta">Son güncelleme: 1 Aralık 2026</p>
  </div>
</header>
<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>10 çalışma</b><span>İlk kez boyun ağrısı yaşayanlarda en güçlü risk etkenleri psikososyaldi (sistematik derleme)</span></div>
        <div class="stat"><b>1.944 kişi</b><span>Yüksek stres bildiren sağlık çalışanlarının bir yıl sonra daha yüksek bel ağrısı puanı bildirme olasılığı yaklaşık iki kat yüksekti (gözlem çalışması)</span></div>
        <div class="stat"><b>15 puan</b><span>Uzun süren bel ağrısında egzersiz yapanların tedavi sonrasındaki ilk değerlendirmede ağrısı, egzersiz yapmayanlara göre 100 üzerinden ortalama bu kadar daha az</span></div>
        <div class="stat"><b>3 yıl</b><span>Düşünce, duygu ve hareketi birlikte ele alan, en fazla 7 seans ve bir pekiştirme seansından oluşan programın uzun süren bel ağrısındaki yararının sürdüğü süre (492 kişi)</span></div>
      </div>
      {g_toc([("ortak", "Stres bedende nereye gider?"), ("boyun", "Boyun ve stres"), ("bel", "Bel ve stres"), ("birlikte", "İkisi birlikte"), ("tedavi", "Ne işe yarar?"), ("egzersizler", "Altı egzersiz"), ("sss", "Sık sorulan sorular"), ("uyari", "Uyarı işaretleri")])}
      <div class="callout"><p><strong>Uygulamak isterseniz.</strong> Bu rehberdeki fikirleri her gün birkaç dakikada denemek için <a href="gorunmez-canta.html">Görünmez Çanta</a>'yı hazırladık: gerginlik haritası, boyun ya da bel için sesli 6 dakikalık seans ve gün içi kontrol.</p></div>
    </div>
  </section>

  <section id="ortak">
    <div class="wrap">
      <p class="eyebrow">Ortak yol</p>
      <h2>Stres bedende nereye gider?</h2>
      <p class="soft">Stres, bedenin zorlayıcı bir duruma hazırlanma tepkisidir. Kısa süreli stres genellikle zararsızdır; uzun sürdüğünde ise boyna ve bele dört yoldan yük bindirebilir. Bu dört yol birbirini besleyebilir: Gerginlik uykuyu bozar, uykusuzluk ağrıyı artırır, ağrı kaygıyı ve hareketten kaçınmayı artırır.</p>
      <div class="snb-loop">
        {SNB_LOOP}
        <ol class="g-facts" style="grid-template-columns:1fr">
          <li><b>Kas gerginliği</b>Laboratuvar çalışmalarında zihinsel stres görevleri sırasında omuzdan enseye uzanan trapez kası daha çok kasıldı ve kısa gevşeme araları azaldı. Bazı araştırmacılar, gün boyu süren hafif ama kesintisiz kasılmanın boyun ve omuz ağrısına katkıda bulunabileceğini düşünüyor; bu henüz kanıtlanmış değil.</li>
          <li><b>Uyku</b>Stres uykuyu bozabilir. Uyku ve ağrı birbirini etkiler; araştırmalar uyku sorunlarının sonraki ağrıyı, ağrının sonraki uykuyu öngördüğünden daha güçlü öngördüğünü gösteriyor.</li>
          <li><b>Ağrı alarmının duyarlılaşması</b>Ağrı, vücudun koruyucu alarm sistemidir. Uzun süren ağrıda bu alarm daha kolay çalmaya başlayabilir; kaygı, yorgunluk ve tehdit duygusu alarmın sesini açabilir. Ağrının şiddeti bu yüzden her zaman doku hasarının büyüklüğünü göstermez. <a href="agriyi-anlamak.html">Ağrıyı anlamak →</a></li>
          <li><b>Korku ve kaçınma</b>Ağrı tehlike gibi algılandığında insan hareketten kaçınabilir. Fizyoterapi gören uzun süren bel ağrılı hastalarda hareket korkusu, ağrıyı felaket gibi yorumlama ve kendine güvenin düşük olması daha kötü sonuçlarla ilişkili bulundu (çalışmaların yöntemsel sınırlılıkları var).</li>
        </ol>
      </div>
    </div>
  </section>

  <section id="boyun">
    <div class="wrap">
      <p class="eyebrow">Ayrı ayrı · Boyun</p>
      <h2>Boyun ve stres</h2>
      <p class="soft">İlk kez boyun ağrısı yaşayanlara bakan 10 çalışmayı inceleyen bir sistematik derlemede, en güçlü risk etkenleri fiziksel değil psikososyal çıktı: çökkün ruh hâli, yüksek rol çatışması ve kişinin kaslarını gergin hissetmesiydi. Fiziksel etkenler arasında en sık bildirilen, uzun süre zorlayıcı ya da aynı duruşta çalışmaktı; bu etkenlerin hiçbiri büyük risk (iki kat ve üzeri) düzeyinde değildi.</p>
      <h3 class="g-h3">Boyunda stresin dalları</h3>
      <div class="kinds g-cmp">
        <div class="kind"><h3>Ense ve omuz gerginliği</h3><dl><dt>Boyun ağrısı</dt><dd>Laboratuvar çalışmalarında stres sırasında trapez kası daha çok kasıldı. Kaslarının gergin olduğunu hissetmek, ilk boyun ağrısı için en güçlü psikososyal risk etkenlerinden biriydi. <a href="boyun-agrisi.html">Boyun ağrısı rehberi →</a></dd></dl></div>
        <div class="kind"><h3>Gerilim tipi baş ağrısı</h3><dl><dt>Baş ağrısı</dt><dd>Çok yaygın bir baş ağrısı türü. NHS sık nedenleri arasında stresi ve uyku sorunlarını sayıyor; ağrı başı saran bir bant gibi hissedilir. The Migraine Trust'a göre boyun ya da omuz kasları da ağrıyabilir. <a href="bas-agrisi.html">Baş ağrısı rehberi →</a></dd></dl></div>
        <div class="kind"><h3>Diş sıkma</h3><dl><dt>Çene</dt><dd>Stres yaşayanlarda diş sıkma olasılığı yaklaşık iki kat daha yüksek bulundu (kanıtın kesinliği düşük). Diş sıkmanın boyunla ilişkisini <a href="dis-sikma.html">diş sıkma</a> ve <a href="boyun-agrisi.html#dis-sikma">boyun ağrısı</a> rehberlerimizde ayrıntılı anlatıyoruz.</dd></dl></div>
        <div class="kind"><h3>Yaygın ağrı</h3><dl><dt>Fibromiyalji</dt><dd>Ağrı boyunla sınırlı kalmayıp bedenin birçok yerine yayılıyorsa, yorgunluk ve dinlendirmeyen uyku da varsa fibromiyalji gibi yaygın ağrı durumları akla gelebilir. Tanıyı hekim koyar. <a href="fibromiyalji.html">Fibromiyalji rehberi →</a></dd></dl></div>
      </div>
      <p class="soft" style="margin-top:16px"><strong>Stresle açıklanmaması gerekenler:</strong> Kola yayılan, uyuşma, karıncalanma ya da güçsüzlükle giden ağrı sinir sıkışmasına işaret edebilir; ayrı değerlendirme gerekir. <a href="boyun-fitigi.html">Boyun fıtığı ve sinir sıkışması →</a></p>
    </div>
  </section>

  <section id="bel">
    <div class="wrap">
      <p class="eyebrow">Ayrı ayrı · Bel</p>
      <h2>Bel ve stres</h2>
      <p class="soft">Yeni başlayan bel ağrılarının çoğu birkaç haftada belirgin şekilde azalır. Ağrının neden bazı kişilerde uzadığını araştıran çalışmalarda ruhsal etkenler öne çıkıyor; ama kanıt her konuda aynı güçte değil.</p>
      <ol class="g-facts">
        <li><b>Ağrının uzaması</b>Bel ağrısını ileriye dönük izleyen çalışmaları değerlendiren bir sistematik derlemede en tutarlı bulgu, ruhsal sıkıntı ve çökkün ruh hâlinin ağrının sürmesini ve yeti kaybını öngörmesiydi (bu çalışmalar ilişkiyi gösterir, neden-sonucu değil). Ağrıyı felaket gibi yorumlamanın rolü için kanıt zayıftı.</li>
        <li><b>Stres ve bir yıl sonrası</b>Danimarka'da 19 hastanede çalışan 1.944 sağlık çalışanında, yüksek stres bildirenlerin bir yıl sonra daha yüksek bel ağrısı puanı bildirme olasılığı yaklaşık iki kat yüksekti. Bu bir gözlem çalışması; neden-sonuç göstermez.</li>
        <li><b>İş yerindeki etkenler: karışık tablo</b>İş yerindeki psikososyal etkenler (iş stresi, iş yükü, iş üzerinde söz hakkı, destek gibi) ile kronik bel ağrısı üzerine 20 yayını birleştiren 2024 tarihli bir meta-analiz anlamlı bir ilişki bulmadı; ancak kanıtın kesinliği çok düşüktü ve araştırmacılar daha iyi çalışmalara ihtiyaç olduğunu vurguladı.</li>
        <li><b>İki yönlü ilişki</b>Stres ağrıyı etkileyebildiği gibi, uzun süren ağrı da stres, kaygı ve uykusuzluk yaratır. Bu yüzden ikisini birlikte ele almak, hangisinin önce geldiğini bulmaya çalışmaktan daha yararlı olabilir.</li>
      </ol>
      <h3 class="g-h3">Belde stresin dalları</h3>
      <div class="kinds g-cmp">
        <div class="kind"><h3>Uzun süren bel ağrısı</h3><dl><dt>Bel ağrısı</dt><dd>Ciddi bir nedeni olmayan bel ağrısında hareketli kalmak ve kademeli egzersiz temel yaklaşım; stres ve uyku da tedavinin parçası. <a href="bel-agrisi.html">Bel ağrısı rehberi →</a></dd></dl></div>
        <div class="kind"><h3>MR bulguları ve ağrı</h3><dl><dt>Ağrıyı anlamak</dt><dd>Ağrısı olmayan birçok kişinin MR'ında da diskte aşınma ve taşma görülür; görüntü ağrının yalnızca bir parçasını anlatır. <a href="agriyi-anlamak.html">Ağrıyı anlamak →</a></dd></dl></div>
        <div class="kind"><h3>Bacağa yayılan ağrı</h3><dl><dt>Stresle açıklanmamalı</dt><dd>Dizin altına, ayağa kadar inen, uyuşma ya da güçsüzlükle giden ağrı sinir sıkışmasına işaret edebilir; ayrı değerlendirme gerekir. <a href="bel-fitigi.html">Bel fıtığı ve siyatik →</a></dd></dl></div>
      </div>
    </div>
  </section>

  <section id="birlikte">
    <div class="wrap">
      <p class="eyebrow">Birlikte</p>
      <h2>Boyun ve bel aynı anda ağrıyorsa</h2>
      <p class="soft">Boyun ve bel ağrısı aynı kişide birlikte görülebilir; daha önce boyun ya da bel ağrısı yaşamış olmak, araştırmalarda boyun ağrısı için incelenen risk etkenleri arasında yer alıyor. Birden fazla bölgede ağrıya yorgunluk, uyku ve dikkat sorunları da eşlik ediyorsa, sinir sisteminin ağrıyı işleme biçimi ön plana çıkıyor olabilir.</p>
      <p class="soft">Ağrı araştırmacıları bu tür ağrıyı, doku hasarı ya da hasar tehdidinden (nosiseptif) ve sinir hasarından (nöropatik) kaynaklanan ağrıdan ayırmak için <strong>nosiplastik ağrı</strong> diye adlandırıyor. Örnekleri arasında fibromiyalji ve gerilim tipi baş ağrısı sayılır; uzun süren bel ağrısının bir bölümünde de görülebilir ve başka ağrılarla birlikte bulunabilir. Bu tür ağrının iltihap giderici ilaçlar, ameliyat ya da enjeksiyon gibi yalnızca ağrıyan bölgeye yönelik tedavilere daha az yanıt verdiği düşünülüyor. Tanıyı ve tedavi kararını hekiminizle birlikte verebilirsiniz.</p>
      <h3 class="g-h3">Ortak yol haritası</h3>
      <ul class="tx">
        <li><b>Hareketi sürdürün</b><span>Boyun ve bel ağrısında kılavuzların ortak önerisi hareketli kalmak ve kademeli egzersiz. Kötü günlerde bırakmak yerine azaltın.</span></li>
        <li><b>Uykuyu koruyun</b><span>Düzenli uyku saatleri ve yatmadan önce sakinleşme zamanı. <a href="uyku.html">İyi uyku için →</a></span></li>
        <li><b>Gerginliği fark edip bırakın</b><span>Omuzları indirmek, dişleri ayırmak, uzun nefes vermek. <a href="kas-gevsetme.html">Kas gevşetme</a> ve <a href="ic-cekis.html">iç çekiş nefesi</a> sesli rehberle.</span></li>
        <li><b>Ağrıyı anlayın</b><span>Ağrının bir alarm olduğunu ve her zaman hasar anlamına gelmediğini bilmek, hareket korkusunu azaltabilir.</span></li>
        <li><b>Gerekirse destek alın</b><span>Stres, kaygı ya da çökkünlük günlük hayatınızı zorluyorsa bir uzmanla konuşmak iyi gelebilir. Bu, ağrınızın “psikolojik” olduğu anlamına gelmez.</span></li>
      </ul>
    </div>
  </section>

  <section id="tedavi">
    <div class="wrap">
      <p class="eyebrow">Tedavi</p>
      <h2>Ne işe yarar?</h2>
      <p class="soft">Kanıtın gücü yaklaşımdan yaklaşıma değişiyor. Kartlarda hem boyun hem bel için ne bildiğimizi ve kanıtın ne kadar güçlü olduğunu özetledik. Tedavi kişiye göre seçilir.</p>
      <div class="kinds g-cmp">
        <div class="kind"><h3>Egzersiz</h3><dl><dt>Bel</dt><dd>Uzun süren bel ağrısında egzersiz yapanların ağrısı tedavi sonrasındaki ilk değerlendirmede, tedavi almayan, olağan bakım ya da plasebo alanlara göre 100 üzerinden ortalama 15 puan daha azdı (Cochrane, 2021; kanıt orta kesinlikte).</dd><dt>Boyun</dt><dd>Amerikan Fizyoterapi Derneği Ortopedi Bölümü'nün 2017 kılavuzu ağrının tipine göre hareket açıklığı, kürek kemiği ve kol güçlendirme, dayanıklılık ve koordinasyon egzersizlerini öneriyor; Avrupa'daki kılavuzlarda egzersiz orta düzeyde öneriliyor.</dd></dl><span class="snb-tag">Kılavuzların ortak önerisi</span></div>
        <div class="kind"><h3>Bilgilendirme ve ağrı eğitimi</h3><dl><dt>Ağrıyı anlamak</dt><dd>Uzun süren kas-iskelet ağrısında, ağrının sinir sistemindeki işleyişini anlatan eğitimi inceleyen 12 randomize çalışmalık bir derlemede ağrıdaki fark küçük ve belirsizdi; yeti kaybında küçük bir iyileşme, hareket korkusunda ise kısa vadede klinik olarak anlamlı bir azalma görüldü.</dd></dl><span class="snb-tag">Küçük etki; en belirgini hareket korkusunda</span></div>
        <div class="kind"><h3>Farkındalık ve bilişsel davranışçı terapi</h3><dl><dt>Bel</dt><dd>ABD'de 342 kişilik bir çalışmada 8 haftalık farkındalık temelli stres azaltma ve bilişsel davranışçı terapi, olağan bakıma göre 26. haftada ağrıda ve günlük işlevde daha fazla iyileşme sağladı. Amerikan Hekimler Koleji (2017) uzun süren bel ağrısında ikisini de seçenekler arasında sayıyor.</dd><dt>Kılavuzlar farklı</dt><dd>İngiltere'nin NICE kılavuzu Temmuz 2026'da bel ağrısında psikolojik tedavilere ilişkin önerilerini, dayandığı kanıtın bir kısmı geri çekildiği için kılavuzdan çıkardı ve yerine yeni bir öneri yapmadı. Bu, psikolojik desteğin işe yaramadığı anlamına gelmez.</dd></dl><span class="snb-tag">Kanıt var, kılavuzlar farklı</span></div>
        <div class="kind"><h3>Bilişsel fonksiyonel terapi</h3><dl><dt>Bel</dt><dd>Avustralya'da 492 kişiyle yapılan RESTORE çalışmasında, fizyoterapistlerin ağrıyla ilgili düşünce, duygu ve hareket alışkanlıklarını kişiye özel ele aldığı bu yöntem (12 haftada en fazla 7 seans ve 26. haftada bir pekiştirme seansı), uzun süren ve günlük hayatı kısıtlayan bel ağrısında yeti kaybını ve ağrıyı olağan bakıma göre azalttı; yarar 3 yıl sonra da büyük ölçüde sürüyordu.</dd></dl><span class="snb-tag">Umut verici: büyük bir çalışma</span></div>
        <div class="kind"><h3>Ağrıyı yeniden işleme terapisi</h3><dl><dt>Bel</dt><dd>Ağrıyı tehlikesiz beyin süreçleri olarak yeniden yorumlamaya odaklanan bu psikolojik yöntemi deneyen 151 kişilik bir çalışmada, 4 haftalık tedaviden sonra bu yöntemi alanların %66'sı ağrısız ya da neredeyse ağrısızdı (plasebo grubunda %20, olağan bakımda %10); kazanımlar bir yıl sonra da büyük ölçüde sürüyordu. Katılımcıların ağrısı hafif-orta düzeydeydi ve bu tek bir çalışma.</dd></dl><span class="snb-tag">Umut verici: tek çalışma</span></div>
        <div class="kind"><h3>Gevşeme ve nefes</h3><dl><dt>Stres için</dt><dd>Kas gevşetmeyi inceleyen 46 çalışmalık bir derlemede stres için 24, kaygı için 21 çalışma yararı destekledi. Döngüsel iç çekiş bir çalışmada ruh hâlini meditasyondan daha çok iyileştirdi. İkisinin de boyun ya da bel ağrısı üzerindeki etkisi ayrıca sınanmadı.</dd></dl><span class="snb-tag">Stres için umut verici</span></div>
        <div class="kind"><h3>Boyunda psikolojik yaklaşımlar</h3><dl><dt>Kılavuzlar</dt><dd>Avrupa kılavuzlarında yalnızca belirli gruplarda (ruh hâli sorunları, psikososyal risk etkenleri ya da karmaşık, uzun süren ağrı) zayıf düzeyde öneriliyor. Amerikan Fizyoterapi Derneği kılavuzu (zayıf düzeyde öneri) kaza sonrası uzun süren boyun ağrısında bilişsel davranışçı ilkelerle kişiye özel, kademeli egzersizi öneriyor.</dd></dl><span class="snb-tag">Seçilmiş hastalarda</span></div>
      </div>
    </div>
  </section>

  <section id="egzersizler">
    <div class="wrap">
      <p class="eyebrow">Evde egzersiz</p>
      <h2>Boyun ve bel için altı egzersiz</h2>
      <p class="soft">İlk üçü boyun ve omuzlar, son üçü bel için. Hareketleri ağrısız aralıkta, yavaşça yapın ve nefesinizi tutmayın. Ağrı belirgin artıyorsa hareketi küçültün; uyuşma, karıncalanma ya da güçsüzlük olursa durun ve bir hekime ya da fizyoterapiste danışın. Sesli ve zamanlayıcılı bir sürüm için: <a href="gorunmez-canta.html#seans">Görünmez Çanta seansı →</a></p>
      {ex_grid(["chin", "scap", "side", "cat", "ptilt", "walk"])}
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(SNB_FAQ)}
    </div>
  </section>

  <section id="uyari">
    <div class="wrap">
      <h2>Ne zaman hemen başvurmalı?</h2>
      <p class="soft">Boyun ve bel ağrısı çoğunlukla zararsızdır. Aşağıdaki durumlar ise başka bir soruna ya da acil bir duruma işaret edebilir.</p>
      <p class="soft"><strong>Hemen 112'yi arayın ya da acil servise gidin:</strong></p>
      <ul class="dots redflags">
        <li>Yüzde kayma ya da bir kolda veya bacakta ani başlayan güçsüzlük ya da uyuşma</li>
        <li>İdrar yapamama ya da tutamama, dışkı kaçırma; kasık, makat ya da uyluk iç yüzünde uyuşma</li>
        <li>Ani başlayan, hayatınızın en şiddetli baş ağrısı</li>
        <li>Ateşle birlikte ense sertliği</li>
        <li>Ani başlayan baş dönmesi, çift görme, konuşma ya da yutma güçlüğü</li>
        <li>Boyun ya da çene ağrısına göğüs ağrısı, nefes darlığı ya da terleme eşlik ediyorsa</li>
        <li>Karın ağrısıyla birlikte ani başlayan çok şiddetli bel ağrısı</li>
        <li>Kendinize zarar verme düşünceleri ya da yoğun umutsuzluk</li>
      </ul>
      <p class="soft"><strong>Beklemeden bir hekime başvurun:</strong></p>
      <ul class="dots redflags">
        <li>Kollarda ya da bacaklarda giderek artan güç kaybı, ellerde beceriksizlik, yürürken dengesizlik</li>
        <li>Trafik kazası, düşme ya da darbeden sonra başlayan ağrı</li>
        <li>Ateş, titreme, nedensiz kilo kaybı ya da kanser öyküsüyle birlikte ağrı</li>
        <li>Dinlenmekle geçmeyen, giderek artan şiddetli gece ağrısı</li>
      </ul>
      {CTA_CARD("Boyun ve bel ağrınız", "boyun ve bel ağrısı")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(SNB_SRC)}
    </div>
  </section>
</main>'''

page("stres-boyun-bel.html", "Stres, Boyun ve Bel Ağrısı",
     "Stres boyna ve bele nasıl yansır? Kas gerginliği, uyku, ağrı alarmı ve hareket korkusu; boyun ve bel için ayrı ayrı araştırmalar, ikisi birlikte ağrıdığında ne düşünülmeli, neyin işe yaradığı, evde altı egzersiz ve uyarı işaretleri.",
     "stres-boyun-bel.html", NECK_CSS + SNB_CSS, SNB_BODY, "",
     seo_title="Stres, Boyun ve Bel Ağrısı: Araştırmalar Ne Diyor? | İhsan Eren",
     condition="Boyun ve bel ağrısı", faq_items=SNB_FAQ)
