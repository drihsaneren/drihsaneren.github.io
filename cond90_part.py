# -*- coding: utf-8 -*-
# BACAK AMPÜTASYONU SONRASI REHABİLİTASYON (REHAB; 26 Aralık 2026). Egzersizler: PIRPAG (ESHT, Temmuz 2026) + Royal Devon (Haziran 2021); doz: North Bristol NHS.
SV["am_ext"] = fig(GRD +
    '<circle class="hd" cx="30" cy="48" r="7"/><path class="fig" d="M33 58 L44 100 M34 64 L20 84 L16 108"/>'
    '<path class="fig" d="M44 103 L78 107 L108 107 L110 97" opacity=".4"/>'
    '<circle cx="72" cy="101" r="6.5" fill="#C8963E"/>'
    f'<path class="fig hl" d="M44 100 L73 90 L86 104">{anim_d("M44 100 L73 90 L86 104;M44 100 L73 90 L92 83;M44 100 L73 90 L86 104", dur="4s")}</path>',
    "Diz düzeltme (havlu üstünde)")
SV["am_abd"] = fig(GRD +
    '<circle class="hd" cx="14" cy="96" r="7"/><path class="fig" d="M22 101 L62 104 M28 98 L48 100"/>'
    '<path class="fig" d="M62 106 L86 99 L104 108" opacity=".45"/>'
    f'<path class="fig hl" d="M62 101 L92 101">{anim_d("M62 101 L92 101;M62 101 L88 82;M62 101 L92 101", dur="4s")}</path>',
    "Yan yatarak kaldırma")
SV["am_bridge"] = fig(GRD +
    '<circle class="hd" cx="12" cy="100" r="7"/><path class="fig" d="M22 107 H44"/><circle cx="82" cy="103" r="8.5" fill="#C8963E"/>'
    f'<path class="fig" d="M56 106 L84 91 L112 101" opacity=".4">{anim_d("M56 106 L84 91 L112 101;M56 90 L84 91 L112 101;M56 106 L84 91 L112 101", dur="4s")}</path>'
    f'<path class="fig hl" d="M20 104 L56 106 L82 91 L96 95">{anim_d("M20 104 L56 106 L82 91 L96 95;M20 104 L56 90 L82 91 L96 95;M20 104 L56 106 L82 91 L96 95", dur="4s")}</path>',
    "Köprü (rulo üstünde)")
SV["am_prone"] = fig(GRD +
    '<circle class="hd" cx="16" cy="98" r="7"/><path class="fig" d="M25 103 H62 M30 103 L18 108"/>'
    '<rect x="88" y="103" width="18" height="8" rx="4" fill="#B9CBC6"/><path class="fig" d="M62 105 H86 L112 100" opacity=".4"/>'
    '<path class="fig hl" d="M62 103 H94"/>'
    '<g><animate attributeName="opacity" values=".2;1;.2" dur="3.2s" repeatCount="indefinite"/><path d="M62 78 V92 M57 87 L62 92 L67 87" stroke="#C8963E" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>',
    "Yüzüstü uzanma")
EXT["am_prone"] = ("Yüzüstü uzanma", "Sağlam bacağınızın üzerinden dönerek yüzüstü yatın. İki kalçanız da yatağa değsin, bacaklarınız düz olsun. Başınızın altına yastık koymayın; sağlam bacağınızın altına bir yastık koyabilirsiniz. Kalçanızın önündeki gerilmeyi hissedin. Kalp, akciğer ya da bel sorununuz nedeniyle yüzüstü yatamıyorsanız fizyoterapistinizden başka bir seçenek isteyin.", "10–15 dakikayla başlayın; günde 2 kez 20–30 dakikaya çıkın")
EXT["am_ext"] = ("Diz düzeltme (havlu üstünde)", "Yatakta oturun, ellerinizle arkadan destek alın. Diz altından ampütasyonda dizinizin altına havlu rulosu koyup dizinizi tam düzeltin, bekleyin ve bırakın. Havluyu yalnızca egzersiz sırasında kullanın, sonra çekin. Diz üstünden ampütasyonda bu hareket yapılmaz.", "5 saniye, en fazla 10 tekrar, günde 2 kez")
EXT["am_abd"] = ("Yan yatarak kaldırma", "Sağlam yanınıza yatın, alttaki bacağınızı bükün. Üstteki ampute bacağınızı gövdenizle aynı hizada, düz tutarak yavaşça kaldırıp indirin. Kalçanız öne ya da arkaya devrilmesin.", "En fazla 10 tekrar, günde 2 kez")
EXT["am_bridge"] = ("Köprü (rulo üstünde)", "Sırtüstü yatın, uyluklarınızın altına sert bir yastık ya da battaniye rulosu koyun. Karnınızı ve kalçanızı sıkıp kalçanızı yataktan kaldırın, bekleyin ve indirin. Nefesinizi tutmayın. Ruloyu hareket bitince çekin.", "5 saniye, en fazla 10 tekrar, günde 2 kez")

AM_FAQ = [
    ("Olmayan ayağım ağrıyor. Bu normal mi?", "Evet, çok sıktır ve hayal ürünü değildir. Hayalet uzuv ağrısı, ampütasyonu olan her 10 kişiden yaklaşık 6'sında görülür. Ekibinize söyleyin; ilaçlar, protez ayarı, masaj, TENS ve ayna çalışması gibi seçenekler denenebilir."),
    ("Ayna çalışması hayalet ağrıya iyi gelir mi?", "Kesin değil. Ayna çalışmasıyla ilgili 8 araştırmayı birleştiren bir analizde ağrı, karşılaştırılan tedavilere göre daha çok azaldı; ama örtülü aynayla karşılaştırıldığında fark bulunmadı ve kanıtın kesinliği çok düşüktü. NHS yine de bunu seçenekler arasında sayıyor. İlk seansları fizyoterapistinizle yapın; rahatsız edici duygular ya da ağrıda artış olursa bırakın."),
    ("Ne zaman protez takarım?", "Yara iyileşip şişlik indikten sonra. İlk protez değerlendirmesi, bulunduğunuz yere göre haftalar sonrasına kalabilir. Protez herkes için uygun olmayabilir; kalp ve akciğer durumu, güç, denge ve hedefleriniz birlikte değerlendirilir. Tekerlekli sandalyeyle de bağımsız yaşamak iyi bir hedeftir."),
    ("Bacağımın altına yastık koyabilir miyim?", "Dinlenirken koymayın. Rahat gelir, ama diz ve kalça bükük kalır, zamanla sertleşir ve protezle yürümeyi zorlaştırır. Dizinizi düz tutun; tekerlekli sandalyede bacak tahtası kullanın."),
    ("Moralim çok bozuk. Bu geçer mi?", "Yas, öfke, kaygı ve çökkünlük sık görülür ve sizin zayıflığınız değildir. Ekibinize söyleyin; danışmanlık, ilaç ve aynı yoldan geçmiş biriyle görüşmek yardımcı olabilir. Kendinize zarar verme düşünceniz varsa beklemeden 112'yi arayın ya da acil servise gidin."),
]

AM_SRC = [
    "NHS. " + ext("https://www.nhs.uk/conditions/amputation/", "Amputation") + ". Son inceleme 17 Şubat 2023.",
    "East Sussex Healthcare NHS Trust / PIRPAG. " + ext("https://www.esht.nhs.uk/wp-content/uploads/2017/06/0103.pdf", "Physiotherapy exercises following transtibial (below knee) amputation") + ".",
    "North Bristol NHS Trust. " + ext("https://www.nbt.nhs.uk/bristol-centre-enablement/services-at-centre/prosthetics/pirpag-exercises", "PIRPAG exercises") + ".",
    "Royal Devon University Healthcare NHS. " + ext("https://www.royaldevon.nhs.uk/media/mbib4lb1/patient-information-leaflet-exercises-for-trans-tibial-amputees-below-knee-amputations-rde-21-033-001.pdf", "Exercises for trans-tibial amputees") + ". Haziran 2021.",
    "Guy's and St Thomas' NHS. " + ext("https://guysandstthomas.nhs.uk/leg-amputation/recovery-after-surgery", "Leg amputation: recovery after surgery") + ".",
    "North Bristol NHS Trust. " + ext("https://www.nbt.nhs.uk/bristol-centre-enablement/services-at-centre/prosthetics/prosthetics-patient-information/falls-information-amputees", "Falls information for amputees") + ". Mart 2026.",
    "St George's NHS. " + ext("https://www.stgeorges.nhs.uk/wp-content/uploads/2023/02/AMR_TTA.pdf", "Transtibial ampütasyon broşürü") + ". 2023.",
    "Limakatso K, Bedwell GJ, Madden VJ, Parker R. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC7556495", "The prevalence and risk factors for phantom limb pain in people with amputations: a systematic review and meta-analysis") + ". PLoS One. 2020;15(10):e0240431.",
    "Limakatso K, Cashin AG, Williams S, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC10193907", "The efficacy of graded motor imagery and its components on phantom limb pain and disability") + ". Can J Pain. 2023;7(1):2188899.",
    "Miller WC, Speechley M, Deathe B. " + ext("https://pubmed.ncbi.nlm.nih.gov/11552197/", "The prevalence and risk factors of falling and fear of falling among lower extremity amputees") + ". Arch Phys Med Rehabil. 2001;82(8):1031–1037.",
]

AM_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Rehabilitasyon rehberi</p>
    <h1>Bacak ampütasyonu sonrası: ilk günlerden proteze</h1>
    <p class="lede">Bacağın bir bölümünü kaybetmek hem bedeni hem hayatı değiştirir. İlk haftalarda yapılan basit şeyler, yani eklemi düz tutmak, güçlenmek, cildi korumak ve düşmemek, sonraki hareketliliğinizin temelini atar. Bu sayfa sizin ve yakınlarınızın ekibinizle konuşmasını kolaylaştırmak için hazırlandı.</p>
    <p class="meta">Son güncelleme: 26 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>Ertesi gün</b><span>Fizyoterapinin çoğu zaman başladığı gün: yatakta ve oturarak basit hareketler</span></div>
        <div class="stat"><b>%64</b><span>Hayalet uzuv ağrısı yaşayanların derlemedeki oranı</span></div>
        <div class="stat"><b>%52</b><span>Son bir yılda düştüğünü söyleyenler (Kanada, bacak ampütasyonu olanlar)</span></div>
        <div class="stat"><b>Her gün</b><span>Güdüğü yıkama, kurulama ve cildine bakma sıklığı</span></div>
      </div>
    </div>
  </section>

  <section id="eklem">
    <div class="wrap two">
      <div>
        <h2>Eklemi düz tutun</h2>
        <ul class="dots">
          <li>Yatarken ve otururken dizinizin ya da güdüğün altına yastık koymayın</li>
          <li>Yatağın diz bölümünü yükseltmeyin; bacağınızı yatağın kenarından sarkıtmayın</li>
          <li>Diz altı ampütasyonda tekerlekli sandalyenin bacak tahtasını kullanın, dizinizi düz uzatın</li>
          <li>Gün içinde sandalyeden kalkıp düz uzanın; ekibiniz uygun görürse yüzüstü yatın</li>
        </ul>
        <p class="soft">Neden? Diz ve kalça uzun süre bükük kalırsa sertleşir. Tam düzelmeyen bir eklemle proteze basmak zorlaşır.</p>
      </div>
      <div>
        <h2>Güdüğün bakımı</h2>
        <ul class="dots">
          <li>Her gün ılık su ve kokusuz sabunla nazikçe yıkayın, iyice kurulayın; uzun süre suda bırakmayın</li>
          <li>Her yanına bakın, göremediğiniz yer için ayna kullanın: kızarıklık, su toplaması, yara</li>
          <li>Çorabı ya da kılıfı her gün değiştirin</li>
          <li>Şişliği azaltan sıkı çorabı yalnızca ekibiniz verdiyse ve gösterdiği gibi kullanın</li>
        </ul>
      </div>
    </div>
  </section>

  <section id="dusme">
    <div class="wrap">
      <p class="eyebrow">Güvenlik</p>
      <h2>Düşmeyi ve öbür ayağı düşünün</h2>
      <div class="kinds">
        <div class="kind"><h3>Gece kalkarken</h3><dl><dt>Unutmak kolay</dt><dd>Uyku arasında bacağınızın eksik olduğunu unutup ayağa kalkabilirsiniz. Tekerlekli sandalyeyi frenli olarak yatağın yanında bulundurun, gece lambası kullanın.</dd></dl></div>
        <div class="kind"><h3>Ekibiniz söylemeden kalkmayın</h3><dl><dt>Transfer</dt><dd>Yataktan sandalyeye geçişi terapistinizle öğrenin. Tek ayak üzerinde zıplamayın; düşebilirsiniz ve sağlam ayağınıza fazla yük biner.</dd></dl></div>
        <div class="kind"><h3>Sağlam ayağı koruyun</h3><dl><dt>Her gün bakın</dt><dd>Diyabet ya da damar hastalığı varsa bu ayak da risk altındadır. İyi oturan ayakkabı giyin, düzenli ayak kontrolüne gidin. <a href="diyabetik-noropati.html">Diyabetik nöropati</a> ve <a href="periferik-arter-hastaligi.html">periferik arter hastalığı</a> rehberlerine bakın.</dd></dl></div>
        <div class="kind"><h3>Ev düzeni</h3><dl><dt>Çıkmadan önce</dt><dd>Kapı genişliği, eşik, banyo ve tuvalet için iş uğraşı terapistinden ya da ekibinizden öneri alın. <a href="ev-guvenligi.html">Ev güvenliği listesi</a> başlangıç için uygundur.</dd></dl></div>
      </div>
    </div>
  </section>

  <section id="egzersizler">
    <div class="wrap">
      <p class="eyebrow">Evde egzersiz</p>
      <h2>Ekibinizin onayıyla dört temel hareket</h2>
      <p class="soft">İngiltere'deki protez merkezlerinde kullanılan egzersiz broşürlerinden seçildi. Çizimler diz altı ampütasyonu gösterir. Hangilerinin size uygun olduğunu ve ne zaman başlayacağınızı fizyoterapistiniz belirler. Yavaş yapın; ağrı ya da akıntı olursa durup haber verin. Sağlam yanınızda kalça protezi varsa bunu mutlaka söyleyin.</p>
      {ex_grid(["am_ext", "am_abd", "am_bridge", "am_prone"], "ex four")}
    </div>
  </section>

  <section id="protez">
    <div class="wrap two">
      <div>
        <h2>Protez süreci</h2>
        <ul class="dots">
          <li>Yara iyileşir, şişlik iner; cilt dokunmaya alıştırılır</li>
          <li>Protez merkezi gücünüzü, dengenizi, kalbinizi ve hedeflerinizi değerlendirir</li>
          <li>İlk protezle ayakta durma, ağırlık aktarma ve yürüme çalışılır</li>
          <li>Güdük küçüldükçe protez yeniden ayarlanır</li>
        </ul>
      </div>
      <div>
        <h2>Protez kullanırken</h2>
        <ul class="dots">
          <li>Takma süresini ekibinizin planıyla yavaş yavaş artırın</li>
          <li>Çıkardıktan sonra cilde bakın; geçmeyen kızarıklık ya da yara varsa takmayı bırakıp merkezinizi arayın</li>
          <li>Vuruyorsa ya da bol geliyorsa kendiniz oynama yapmayın</li>
        </ul>
      </div>
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(AM_FAQ)}
    </div>
  </section>

  <section id="uyari">
    <div class="wrap">
      <h2>Ne zaman yardım istemeli?</h2>
      <p class="soft"><strong>Hemen 112'yi arayın:</strong></p>
      <ul class="dots redflags">
        <li>Ani nefes darlığı, göğüs ağrısı ya da bayılma</li>
        <li>Güdükten basmakla durmayan kanama</li>
        <li>Sağlam bacağınızda ya da güdükte aniden başlayan şiddetli ağrı, soğukluk, solukluk, uyuşma ya da güçsüzlük (ani damar tıkanması olabilir)</li>
        <li>Ateş ya da enfeksiyon belirtisiyle birlikte kafa karışıklığı, hızlı soluma, uykuya eğilim ya da kendini çok kötü hissetme</li>
      </ul>
      <p class="soft"><strong>Aynı gün ekibinize ya da acil servise başvurun:</strong></p>
      <ul class="dots redflags">
        <li>Güdükte artan kızarıklık, sıcaklık, şişlik, akıntı, kötü koku ya da siyahlaşma; ateş ya da titreme</li>
        <li>Düşme ya da darbe sonrası dikişlerin açılması veya şiddetli ağrı</li>
        <li>Güdükte, uylukta ya da öbür baldırda yeni şişlik, sıcaklık ve ağrı (damarda pıhtı olabilir)</li>
        <li>Sağlam ayakta yeni yara ya da yavaş gelişen renk değişikliği</li>
      </ul>
      <p class="soft"><strong>Kontrolü beklemeden haber verin:</strong></p>
      <ul class="dots redflags">
        <li>Uykunuzu bozan hayalet ya da güdük ağrısı, geçmeyen çökkünlük, protezin vurması</li>
      </ul>
      {CTA_CARD("Bacak ampütasyonu sonrası güçlenme, denge ve evde güvenli hareket", "bacak ampütasyonu sonrası rehabilitasyon")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(AM_SRC)}
    </div>
  </section>
</main>'''

page("ampute-rehabilitasyonu.html", "Bacak Ampütasyonu Sonrası",
     "Bacak ampütasyonundan sonra eklemi düz tutma, güdük bakımı, düşmeyi önleme, hayalet ağrı, dört temel hareket ve protez süreci.",
     "ampute-rehabilitasyonu.html", NECK_CSS, AM_BODY, "",
     seo_title="Bacak Ampütasyonu Sonrası Rehabilitasyon | İhsan Eren",
     condition="Alt ekstremite ampütasyonu", faq_items=AM_FAQ)
