# -*- coding: utf-8 -*-
# UYLUKTA UYUŞMA VE YANMA: MERALGİA PARESTETİKA (Hastalık rehberi; bölge: diz = Kalça ve diz; 16 Aralık 2026).
# Egzersizler ve dozlar Royal Berkshire NHS gebelik broşüründen (Haziran 2025); gebelik dışında sınanmadığı sayfada yazılı.

SV["mp_edge"] = fig(GRD +
    '<path class="obj" d="M8 84 H74 M14 84 V112 M68 84 V112"/><circle class="hd" cx="16" cy="71" r="7"/>'
    '<path class="fig" d="M25 77 H66"/>'
    f'<path class="fig hl" d="M66 77 L86 84 L90 102">{anim_d("M66 77 L86 79 L92 97;M66 77 L84 86 L87 104;M66 77 L86 79 L92 97", dur="5s")}</path>'
    '<path class="fig" d="M66 77 L52 54 L70 60 M30 76 L42 64 L55 56"/>',
    "Yatak kenarında kalça germe")
SV["mp_quad"] = fig(GRD +
    '<circle class="hd" cx="16" cy="94" r="7"/><path class="fig" d="M25 99 H62 M62 104 L82 94 L96 108"/>'
    f'<path class="fig hl" d="M62 98 L88 100 L70 84">{anim_d("M62 98 L88 100 L92 82;M62 98 L88 100 L66 86;M62 98 L88 100 L92 82", dur="5s")}</path>'
    f'<path class="band" d="M44 84 L70 84">{anim_d("M44 84 L92 82;M44 84 L66 86;M44 84 L92 82", dur="5s")}</path>'
    '<path class="fig" d="M30 98 L44 84"/>',
    "Yan yatarak ön uyluk germe")
SV["mp_clam"] = fig(GRD +
    '<circle class="hd" cx="16" cy="96" r="7"/><path class="fig" d="M25 102 H58 M58 106 L80 98 L98 108 M30 101 L46 92"/>'
    f'<path class="fig hl" d="M58 102 L80 94 L98 105">{anim_d("M58 102 L80 94 L98 105;M58 102 L76 72 L98 105;M58 102 L80 94 L98 105")}</path>',
    "İstiridye")
EXT["mp_edge"] = ("Yatak kenarında kalça germe", "Bacaklarınız yatağın kenarından sarkacak biçimde sırtüstü uzanın. Sağlam dizinizi göğsünüze doğru çekin, şikâyetli bacağınızı kenardan aşağı sarkıtın. Kalçanızın önünde hafif bir gerilme hissedin.", "En az 30 saniye tutun, günde 3 kez")
EXT["mp_quad"] = ("Yan yatarak ön uyluk germe", "Sağlam tarafınıza, dizleriniz bükülü yatın. Üstte kalan şikâyetli bacağınızın bileğine bir havlu geçirin ve topuğunuzu kalçanıza doğru çekin. Kalçanız düz kalsın, beliniz çukurlaşmasın.", "En az 30 saniye tutun, günde 3 kez")
_ex2("mp_bridge", "bridge", "Ayaklar açık köprü", "Sırtüstü yatın; dizleriniz bükülü, ayaklarınız yerde ve birbirinden açık olsun. Karnınızı hafifçe içeri çekin, kalçanızı sıkarak yavaşça yukarı kaldırın, bekleyin ve yavaşça indirin.", "10 saniye tutun, 10 tekrar, günde 3 kez")
EXT["mp_clam"] = ("İstiridye", "Dizleriniz ve kalçalarınız bükülü yan yatın, bacaklarınız üst üste olsun. Ayak bilekleriniz birlikte dururken üstteki dizinizi kaldırıp indirin. Kalçanız geriye dönmesin. Şikâyetli tarafınıza yatmak rahatsız ediyorsa o yanı atlayın.", "10 tekrar, sonra öbür yan; günde 3 kez")

MP_FAQ = [
    ("Bel fıtığından farkı ne?", "Meralgia parestetikada uyuşma ve yanma uyluğun ön-dış yüzündedir ve bacakta güçsüzlük olmaz, çünkü etkilenen sinir yalnızca his taşır. Ağrı belden başlıyor, dizin altına iniyor ya da bacakta güçsüzlük eşlik ediyorsa belden çıkan bir sinir kökü etkilenmiş olabilir; muayene gerekir."),
    ("Kendiliğinden geçer mi?", "Çoğu kişide gidişi iyidir; ağrı ve karıncalanma zamanla azalır, uyuşma ise bazen kalıcı olabilir. Küçük bir çalışmada 29 kişinin 20'sinde (%69) yakınmalar özel bir tedavi olmadan tamamen ya da kısmen düzeldi."),
    ("Hangi giysiler artırır?", "Bel ve kasık çevresini sıkan her şey: dar pantolon, sıkı kemer, korse ya da bele takılan ağır alet kemeri. Bol giysi giymeyi deneyebilirsiniz."),
    ("Gebelikte başladı, ne yapabilirim?", "Büyüyen rahim sinire baskı yapabilir. Bol giysi giyebilir, uzun süre ayakta durmaktan kaçınabilir, gebelik yastığıyla sağlam tarafınıza yatabilirsiniz. Belirtiler genellikle doğumdan sonra geçer. Egzersizlere başlamadan önce sizi izleyen hekime ya da fizyoterapistinize danışın."),
    ("İğne ya da ameliyat gerekir mi?", "Çoğu kişide gerekmez. Yakınmalar sürerse hekiminiz sinirin çevresine kortizon iğnesi önerebilir; ameliyat diğer yollar yetmediğinde düşünülür. 2012 tarihli Cochrane derlemesi bu tedavileri karşılaştıran güvenilir çalışma bulamadı ve kanıtı zayıf olarak nitelendirdi."),
]

MP_SRC = [
    "Hazell T. " + ext("https://patient.info/brain-nerves/meralgia-paraesthetica-leaflet", "Meralgia paraesthetica") + ". Patient.info. 15 Eylül 2023.",
    "Patient.info. " + ext("https://patient.info/doctor/neurology/meralgia-paraesthetica-pro", "Meralgia paraesthetica (hekimler için)") + ".",
    "Scholz C, Hohenhaus M, Pedro MT, Uerschels AK, Dengler NF. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC10622057", "Meralgia paresthetica: relevance, diagnosis, and treatment") + ". Dtsch Arztebl Int. 2023;120(39):655–661.",
    "Khalil N, Nicotra A, Rakowicz W. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC7197425", "Treatment for meralgia paraesthetica") + ". Cochrane Database Syst Rev. 2012;(12):CD004159.",
    "Parisi TJ, Mandrekar J, Dyck PJB, Klein CJ. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC3198972", "Meralgia paresthetica: relation to obesity, advanced age, and diabetes mellitus") + ". Neurology. 2011;77(16):1538–1542.",
    "Gomez YDLC, Remotti E, Momah DU, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC10019995/", "Meralgia paresthetica review: update on presentation, pathophysiology, and treatment") + ". Health Psychol Res. 2023;11:71454.",
    "Royal Berkshire NHS Foundation Trust. " + ext("https://royalberkshire.nhs.uk/media/imwotfz3/physio-meralgia-paraesthetica-in-pregnancy.pdf", "Meralgia paraesthetica in pregnancy") + ". Haziran 2025.",
]

MP_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Hastalık rehberi</p>
    <h1>Uylukta uyuşma ve yanma (meralgia parestetika)</h1>
    <p class="lede">Uyluğunuzun ön-dış yüzünde yanma, karıncalanma ya da uyuşma mı var? Ayakta durunca artıyor, oturunca hafifliyor mu? Kasıktan geçip uyluğun derisine his taşıyan bir sinir sıkışmış olabilir. Çoğu kişide gidişi iyidir ve ilk adım basittir: sinire baskı yapan şeyi bulup azaltmak.</p>
    <p class="meta">Son güncelleme: 16 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>Yalnız his</b><span>Etkilenen sinir kas çalıştırmaz; bacakta güçsüzlük varsa başka bir neden aranır</span></div>
        <div class="stat"><b>~50 yaş</b><span>ABD'de bir bölgede yapılan araştırmada ortalama tanı yaşı</span></div>
        <div class="stat"><b>5 kişide 1</b><span>Belirtilerin iki uylukta birden görüldüğü kişilerin yaklaşık oranı</span></div>
        <div class="stat"><b>29'da 20</b><span>Küçük bir çalışmada özel bir tedavi olmadan tamamen ya da kısmen düzelenler</span></div>
      </div>
    </div>
  </section>

  <section id="nedir">
    <div class="wrap two">
      <div>
        <h2>Nedir, ne hissedilir?</h2>
        <p class="soft">Uyluğun dış yan derisinin sinirinin kasık bölgesinde sıkışmasıdır. Bu sinir yalnızca his taşır.</p>
        <ul class="dots">
          <li>Uyluğun ön-dış yüzünde yanma, batma, karıncalanma ya da uyuşma</li>
          <li>Hafif dokunmaya, kumaşın sürtünmesine ya da sıcağa aşırı hassasiyet</li>
          <li>Uzun süre ayakta durunca ve yürüyünce artma</li>
          <li>Oturunca ya da kalçayı bükerek yatınca çoğu zaman hafifleme; uzun süre oturmak bazı kişilerde artırabilir</li>
        </ul>
      </div>
      <div>
        <h2>Kimlerde daha sık?</h2>
        <ul class="dots">
          <li>Dar pantolon, sıkı kemer, korse ya da alet kemeri kullananlarda</li>
          <li>Fazla kilolu kişilerde ve gebelerde</li>
          <li>Diyabeti olanlarda: ABD'de yapılan bir araştırmada diyabetlilerde yaklaşık 7,5 kat daha sık görüldü; başka çalışmalarda bu ilişki bulunmadı</li>
          <li>Emniyet kemeri yaralanmasından ya da kasık fıtığı ameliyatı gibi bazı ameliyatlardan sonra</li>
        </ul>
        <p class="soft">Çoğu zaman belirgin bir neden bulunamaz.</p>
      </div>
    </div>
  </section>

  <section id="fark">
    <div class="wrap">
      <h2>Uyluk ağrısında ipuçları</h2>
      <div class="kinds">
        <div class="kind"><h3>Meralgia parestetika</h3><dl><dt>İpucu</dt><dd>Uyluğun ön-dış yüzünde, dizin üstünde kalan yanma ve uyuşma; güç kaybı yok.</dd></dl></div>
        <div class="kind"><h3>Belden gelen sinir ağrısı</h3><dl><dt>İpucu</dt><dd>Belden yayılan, uyluğun iç yüzüne ya da dizin altına inen ağrı; refleks kaybı ya da güçsüzlük eşlik edebilir. <a href="bel-fitigi.html">Bel fıtığı ve siyatik</a> rehberi.</dd></dl></div>
        <div class="kind"><h3>Femoral sinir sorunu</h3><dl><dt>İpucu</dt><dd>Dizi düzeltmekte güçlük ya da dizde boşalma; güç kaybı olduğu için beklemeden muayene gerekir.</dd></dl></div>
        <div class="kind"><h3>Kalça yan ağrısı</h3><dl><dt>İpucu</dt><dd>Kalçanın yan çıkıntısında, basınca ve üzerine yatınca artan ağrı; uyuşma beklenmez. <a href="kalca-yan-agrisi.html">Kalça yan ağrısı</a> rehberi.</dd></dl></div>
        <div class="kind"><h3>Kalça kireçlenmesi</h3><dl><dt>İpucu</dt><dd>Çoğunlukla kasıkta ağrı ve çorap giyerken zorlanma. <a href="kalca-kireclenmesi.html">Kalça kireçlenmesi</a> rehberi.</dd></dl></div>
      </div>
    </div>
  </section>

  <section id="tani">
    <div class="wrap">
      <h2>Tanı nasıl konur?</h2>
      <p class="soft">Tanı genellikle anlattıklarınız ve muayeneyle konur. Hekiminiz uyluktaki his değişikliğinin sınırını çizer, kas gücünüze ve reflekslerinize bakar; leğen kemiğinin ön çıkıntısının hemen altına bastırmak ya da kalçayı arkaya açmak yakınmanızı ortaya çıkarabilir. Çoğu kişide başka tetkik gerekmez. Belirtiler tipik değilse ya da leğen bölgesinde sinire basan bir oluşumdan şüpheleniliyorsa ultrason ya da MR istenebilir.</p>
    </div>
  </section>

  <section id="tedavi">
    <div class="wrap">
      <p class="eyebrow">Tedavi</p>
      <h2>Neler yapılabilir?</h2>
      <div class="kinds">
        <div class="kind"><h3>Baskıyı azaltmak</h3><dl><dt>İlk adım</dt><dd>Bel ve kasığı sıkan giysi, kemer ve korseyi bırakabilirsiniz. Belinizde ağır alet kemeri taşımaktan kaçının.</dd></dl></div>
        <div class="kind"><h3>Duruşu değiştirmek</h3><dl><dt>Günlük hayat</dt><dd>Uzun süre ayakta kalmanız gerekiyorsa ara ara oturun. Şikâyetli tarafınıza yatmaktan kaçınabilirsiniz.</dd></dl></div>
        <div class="kind"><h3>Kilo</h3><dl><dt>Gerekiyorsa</dt><dd>Fazla kilonuz varsa kilo vermek baskıyı azaltabilir; ancak yakınmayı geçireceği garanti değildir.</dd></dl></div>
        <div class="kind"><h3>Fizyoterapi</h3><dl><dt>İçerik</dt><dd>Kalça önünü germe, kalça ve gövde kaslarını güçlendirme, kişiye göre el uygulamaları. Yaygın olarak öneriliyor, ama etkisini gösteren kanıt zayıf.</dd></dl></div>
        <div class="kind"><h3>İlaç, iğne, ameliyat</h3><dl><dt>Karar</dt><dd>Sinir ağrısı için ilaç gerekip gerekmediğine hekiminiz karar verir. Kortizon iğnesinden sonra iyileşme bildiren çalışmalar var, ama karşılaştırma grubu içermiyorlar. Ameliyat az sayıda kişide gerekir.</dd></dl></div>
      </div>
    </div>
  </section>

  <section id="egzersizler">
    <div class="wrap">
      <p class="eyebrow">Evde egzersiz</p>
      <h2>Kalça önü ve kalça kasları için dört egzersiz</h2>
      <p class="soft">Hareketler ve sayılar bir NHS hastanesinin gebeler için hazırladığı broşürden alındı; bu hastalıkta en iyi egzersiz dozunu gösteren bir araştırma yok. Yanma ya da uyuşma artarsa hareketi bırakın ve fizyoterapistinize danışın. Gebeyseniz başlamadan önce sizi izleyen hekime sorun; iki uyluğunuz da etkilendiyse hangi tarafa yatacağınızı fizyoterapistinizle belirleyin. Kalça protezi olanlar başlamadan önce cerrahına danışmalıdır.</p>
      {ex_grid(["mp_edge", "mp_quad", "mp_bridge", "mp_clam"], "ex four")}
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(MP_FAQ)}
    </div>
  </section>

  <section id="uyari">
    <div class="wrap">
      <h2>Ne zaman hekime başvurmalı?</h2>
      <p class="soft"><strong>Hemen acil servise gidin:</strong></p>
      <ul class="dots redflags">
        <li>İdrar ya da dışkı kontrolünde değişiklik veya kasık ve makat çevresinde uyuşma</li>
        <li>Bacakta aniden başlayan ya da hızla artan güçsüzlük</li>
        <li>Bacakta birden başlayan soğukluk, solukluk ya da renk değişikliği</li>
        <li>Bacakta şişlikle birlikte nefes darlığı ya da göğüs ağrısı (112)</li>
      </ul>
      <p class="soft"><strong>Beklemeden bir hekime başvurun:</strong></p>
      <ul class="dots redflags">
        <li>Bacağınızda güçsüzlük varsa, diziniz boşalıyorsa ya da ağrı belden dizin altına iniyorsa</li>
        <li>Tek bacakta şişlik, sıcaklık ve kızarıklık varsa (aynı gün; damarda pıhtı olabilir)</li>
        <li>Uyuşmaya açıklanamayan kilo kaybı, ateş ya da karında veya kasıkta ele gelen bir şişlik eşlik ediyorsa</li>
      </ul>
      <p class="soft">Bunlar yoksa da yakınmalarınız birkaç haftadır sürüyor ya da giderek artıyorsa tanının kesinleşmesi için hekiminize görünebilirsiniz.</p>
      {CTA_CARD("Uyluğunuzdaki uyuşma ve ağrı", "uylukta uyuşma (meralgia parestetika)")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(MP_SRC)}
    </div>
  </section>
</main>'''

page("uylukta-uyusma.html", "Uylukta Uyuşma ve Yanma",
     "Uyluğun dış yanında yanma ve uyuşma: meralgia parestetika nedir, bel fıtığından nasıl ayrılır, neden olur? Giysi önerileri, dört egzersiz ve uyarı işaretleri.",
     "uylukta-uyusma.html", NECK_CSS, MP_BODY, "",
     seo_title="Uylukta Uyuşma ve Yanma: Meralgia Parestetika | İhsan Eren",
     condition="Meralgia parestetika", faq_items=MP_FAQ)
