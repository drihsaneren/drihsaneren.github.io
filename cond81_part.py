# -*- coding: utf-8 -*-
# KOMPLEKS BÖLGESEL AĞRI SENDROMU (Hastalık rehberi; bölge: genel; 16 Aralık 2026). Temel kaynak: RCP 2018 (2. baskı) + Cochrane 2022.

SV["ka_touch"] = fig(
    '<path class="obj" d="M8 92 H112"/><path class="fig" d="M14 82 H62 L84 78 M62 82 L86 84 M62 82 L84 90 M60 78 L72 68"/>'
    f'<g>{anim_t("0 0;34 0;0 0", dur="4s")}<rect x="24" y="66" width="20" height="10" rx="4" fill="#C8963E"/><path class="fig hl" d="M34 66 L30 46 L14 32"/></g>',
    "Farklı dokularla dokunma")
SV["ka_mirror"] = fig(
    '<path class="obj" d="M8 98 H112 M60 98 V38" stroke-width="4"/><circle class="hd" cx="38" cy="20" r="8"/>'
    '<path class="fig" d="M38 30 V60 M38 38 L24 56 L30 84"/><path class="fig" d="M38 38 L74 58 L92 84" opacity=".35"/>'
    f'<g>{anim_t("0 30 84;-14 30 84;0 30 84", dur="4s", typ="rotate")}<path class="fig hl" d="M30 84 L42 78 M30 84 L44 86 M30 84 L40 92"/></g>'
    '<path d="M47 22 L60 52" fill="none" stroke="#C8963E" stroke-width="2" stroke-dasharray="3 3"/>',
    "Ayna çalışması")
EXT["ka_touch"] = ("Dokunmaya alıştırma", "Önce ağrısız bir bölgeye yumuşak bir kumaşla dokunun ve bu hissi aklınızda tutun. Sonra aynı kumaşla dayanabildiğiniz yerden başlayıp daha hassas yere doğru ilerleyin. Alıştıkça daha pürüzlü dokulara geçin. Başta rahatsız edebilir; dayanılmaz olursa bırakın ve daha yumuşak bir dokuyla deneyin. Açık yara varsa yapmayın.", "1–2 dakika, gün içinde sık sık")
EXT["ka_mirror"] = ("Ayna çalışması", "Yalnızca fizyoterapistiniz gösterdikten sonra yapın. Ağrılı kolunuz aynanın arkasında kalsın. Önce aynadaki sağlam elin görüntüsüne hareket etmeden bakın, sonra iki elinizi aynı anda ve aynı biçimde yavaşça oynatın. Ağrı ya da tutukluk artarsa durup yalnızca görüntüye bakın. Tuhaf ya da rahatsız edici bir his olursa aynayı bırakıp iki elinize birden bakın.", "Günde 4–5 kez, her biri en fazla 10 dakika")
_ex2("ka_move", "el_ackapa", "Nazik hareket", "Ağrılı elinizi ya da ayağınızı rahat edebildiğiniz aralıkta yavaşça oynatın; elinizi açıp kapatın, bileğinizi çevirin. Ağrıyı şiddetle artıran zorlamadan kaçının.", "Kısa sürelerle; sıklığını fizyoterapistinizle belirleyin")
_ex2("ka_breath", "br_breath", "Gevşeme nefesi", "Rahat bir yere oturun, omuzlarınızı bırakın. Burnunuzdan yavaşça nefes alın, dudaklarınızı hafifçe büzerek daha uzun sürede verin. Gerginlik ağrı alevlenmelerini tetikleyebilir.", "Rahat ettiğiniz sürece")

KA_FAQ = [
    ("Bu ağrı psikolojik mi?", "Hayır. İngiltere Kraliyet Hekimler Koleji'nin kılavuzundaki hasta metni bunu açıkça söylüyor: hastalık “zihninizde” değildir ve düşünme biçiminiz buna yol açmaz. Korku ve kaygı ise ağrıyı artırabilir; bu yüzden ruhsal destek tedavinin bir parçasıdır."),
    ("Geçer mi?", "Çoğu kişide ağrı kendiliğinden ya da tedaviyle tamamen veya kısmen düzelir; kılavuza göre bu oran yaklaşık %80'dir. Bazı kişilerde ise düzelmez: yaklaşık %15'inde dinmeyen ağrı ve bedensel kısıtlılık iki yıl sonra da sürer."),
    ("Elimi ya da ayağımı dinlendirmeli miyim?", "Uzun süre hareketsiz bırakmak tutukluğa yol açabilir ve yakınmaları artırabilir. Öte yandan ağrıyı şiddetle artıran zorlamalı hareketler de önerilmez. Hedef, ağrılı bölgeyi nazikçe ve sık sık günlük işlerde kullanmaktır."),
    ("Kesin tanı koyan bir test var mı?", "Hayır. Tanı muayeneyle konur ve Budapeşte ölçütleri kullanılır. Kan tahlili, röntgen ya da başka tetkikler enfeksiyon, kırık ya da pıhtı gibi başka nedenleri dışlamak için istenebilir."),
    ("Fizyoterapinin işe yaradığı kanıtlandı mı?", "Kılavuz erken ve nazik rehabilitasyonu öneriyor, ama kanıt zayıf. 34 çalışmayı (1.339 kişi) inceleyen 2022 Cochrane derlemesi, kanıtın kesinliğini çok düşük buldu; hangi yöntemin ne kadar yararlı olduğu henüz bilinmiyor. Programı size göre ayarlamak bu yüzden önemli."),
]

KA_SRC = [
    "Royal College of Physicians. " + ext("https://www.rcp.ac.uk/media/4uijppdz/complex-regional-pain-syndrome-in-adults-second-edition_0.pdf", "Complex regional pain syndrome in adults: UK guidelines for diagnosis, referral and management in primary and secondary care") + ". 2. baskı, 2018.",
    "Smart KM, Ferraro MC, Wand BM, O'Connell NE. " + ext("https://www.cochrane.org/evidence/CD010853_does-physiotherapy-improve-pain-and-disability-adults-complex-regional-pain-syndrome", "Physiotherapy for pain and disability in adults with complex regional pain syndrome (CRPS) types I and II") + ". Cochrane Database Syst Rev. 2022;(5):CD010853.",
    "NHS. " + ext("https://www.nhs.uk/conditions/complex-regional-pain-syndrome/symptoms/", "Complex regional pain syndrome: symptoms") + "; " + ext("https://www.nhs.uk/conditions/complex-regional-pain-syndrome/treatment/", "treatment") + ".",
    "Misidou C, Papagoras C. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC7045919", "Complex regional pain syndrome: an update") + ". Mediterr J Rheumatol. 2019;30(1):16–25.",
    "NHS Ayrshire & Arran. " + ext("https://www.nhsaaa.net/wp-content/uploads/MIS17-118-CC-Desensitisation-CRPS-A5-leaflet.pdf", "Desensitisation: complex regional pain syndrome (CRPS)") + ". Haziran 2020.",
    "NHS Ayrshire & Arran. " + ext("https://nhsaaa.net/wp-content/uploads/MIS17-115-GD-Mirror-Therapy-CRPS.pdf", "Mirror therapy: complex regional pain syndrome (CRPS)") + ". Haziran 2020.",
    "East Kent Hospitals University NHS Foundation Trust. " + ext("https://leaflets.ekhuft.nhs.uk/s3/leaflets/complex-regional-pain-syndrome-crps/0cf1693d-1425-44fd-a801-e39314b88c3a.p1710924222.pdf", "Complex regional pain syndrome (CRPS)") + ". Mart 2024.",
]

KA_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Hastalık rehberi</p>
    <h1>Kompleks bölgesel ağrı sendromu</h1>
    <p class="lede">Bir kırık, burkulma ya da ameliyattan sonra eliniz veya ayağınız beklenenden çok daha fazla mı ağrıyor? Deride renk ve ısı değişikliği, şişlik ve en hafif dokunuşa bile hassasiyet mi var? Bu tabloya kompleks bölgesel ağrı sendromu denir; eski kaynaklarda Sudeck atrofisi ya da refleks sempatik distrofi adıyla da geçer. Ağrı gerçektir, çoğu kişide zamanla azalır ve erken başlayan nazik hareket tedavinin merkezindedir.</p>
    <p class="meta">Son güncelleme: 16 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>100.000'de 20–26</b><span>Avrupa'da bir yılda yeni hastalanan kişi sayısı (tahmini)</span></div>
        <div class="stat"><b>~%80</b><span>Ağrısı tamamen ya da kısmen düzelenler (İngiltere kılavuzu, tahmini)</span></div>
        <div class="stat"><b>%15</b><span>İki yıl sonra da dinmeyen ağrı ve bedensel kısıtlılık yaşayanlar (yaklaşık)</span></div>
        <div class="stat"><b>%9</b><span>Ortada hiçbir yaralanma yokken başlayanlar</span></div>
      </div>
    </div>
  </section>

  <section id="nedir">
    <div class="wrap two">
      <div>
        <h2>Nedir, ne hissedilir?</h2>
        <p class="soft">Vücudun bir yaralanmaya beklenenden güçlü tepki vermesidir. Çoğunlukla tek kolda ya da bacakta olur; tam nedeni bilinmiyor.</p>
        <ul class="dots">
          <li>Yaralanmayla orantısız, yanıcı, batıcı ya da sızlayan sürekli ağrı</li>
          <li>Hafif dokunuşta, giysi değince ya da ısı değişince ağrı</li>
          <li>Deride kızarma, morarma ya da solma; öbür tarafa göre daha sıcak ya da soğuk olma</li>
          <li>Şişlik, terleme değişikliği, tırnak ve kıllarda değişim</li>
          <li>Tutukluk, titreme, güçsüzlük ya da hareketi başlatmakta zorlanma</li>
        </ul>
      </div>
      <div>
        <h2>Ne zaman ortaya çıkar?</h2>
        <ul class="dots">
          <li>En çok kırık, burkulma ya da ameliyat gibi bir yaralanmadan sonra; el bileği kırığı iyi bilinen bir örnektir</li>
          <li>Yaralanmanın hafif olması hastalığı dışlamaz</li>
          <li>Kol ve el, bacağa göre daha sık etkilenir</li>
          <li>Kadınlarda daha sıktır; ABD'de bir bölgede yapılan araştırmada her 1 erkeğe karşılık 4 kadın hastalandı</li>
        </ul>
        <p class="soft">Alçı ya da askıyla uzun süre hareketsiz kalmanın da hastalığın başlamasıyla ilişkili olduğu bildiriliyor.</p>
      </div>
    </div>
  </section>

  <section id="tani">
    <div class="wrap">
      <p class="eyebrow">Tanı</p>
      <h2>Budapeşte ölçütleri neye bakar?</h2>
      <p class="soft">Tanı için önce yaralanmayla açıklanamayacak kadar şiddetli, süren bir ağrı ve bunu daha iyi açıklayan başka bir hastalığın bulunmaması gerekir. Hekim ayrıca aşağıdaki dört grubu değerlendirir: en az üçünde yakınmanız olmalı, en az ikisinde muayenede bulgu görülmelidir.</p>
      <div class="kinds">
        <div class="kind"><h3>Duyu</h3><dl><dt>Örnek</dt><dd>Hafif dokunuşta ya da iğne batmasında aşırı ağrı.</dd></dl></div>
        <div class="kind"><h3>Isı ve renk</h3><dl><dt>Örnek</dt><dd>İki taraf arasında ısı farkı, deride renk değişikliği.</dd></dl></div>
        <div class="kind"><h3>Şişlik ve terleme</h3><dl><dt>Örnek</dt><dd>Şişme, öbür taraftan farklı terleme.</dd></dl></div>
        <div class="kind"><h3>Hareket, deri, tırnak</h3><dl><dt>Örnek</dt><dd>Hareket kısıtlılığı, güçsüzlük, titreme; kıl, tırnak ya da deride değişim.</dd></dl></div>
      </div>
      <p class="soft" style="margin-top:18px">Bu liste kendi kendinize tanı koymanız için değildir; enfeksiyon, pıhtı ve kaynamamış kırık benzer görünebilir.</p>
    </div>
  </section>

  <section id="tedavi">
    <div class="wrap">
      <p class="eyebrow">Tedavi</p>
      <h2>Dört ayak birlikte yürür</h2>
      <p class="soft">İngiltere kılavuzu dört başlığı eşit önemde görüyor ve birlikte sunulmasını öneriyor.</p>
      <div class="kinds">
        <div class="kind"><h3>Bilgi</h3><dl><dt>Neden önemli?</dt><dd>Ağrının ne anlama geldiğini bilmek, ağrılı bölgeyi yeniden kullanmayı kolaylaştırabilir.</dd></dl></div>
        <div class="kind"><h3>Fizyoterapi ve ergoterapi</h3><dl><dt>İçerik</dt><dd>Mümkün olduğunca erken, nazik hareket; günlük işlerde kullanma, dokunmaya alıştırma, ayna çalışması. Yalnızca bu konuda deneyimli biriyle.</dd></dl></div>
        <div class="kind"><h3>Ağrı tedavisi</h3><dl><dt>Karar</dt><dd>İlaç gerekip gerekmediğine hekiminiz karar verir. Amaç çoğu zaman hareket edebilecek kadar rahatlamaktır.</dd></dl></div>
        <div class="kind"><h3>Ruhsal destek</h3><dl><dt>Neden?</dt><dd>Uzun süren ağrı kaygı ve çökkünlüğe yol açabilir; destek almak bununla baş etmeyi kolaylaştırabilir.</dd></dl></div>
      </div>
    </div>
  </section>

  <section id="egzersizler">
    <div class="wrap">
      <p class="eyebrow">Evde</p>
      <h2>Fizyoterapistinizle birlikte yürüteceğiniz dört çalışma</h2>
      <p class="soft">Dokunma ve ayna çalışmasının süreleri NHS broşürlerinden alındı; öteki ikisi için kaynaklarda süre verilmiyor. Küçük adımlarla başlayın. İyi günde fazlasını yapıp kötü günde bırakmak yerine her gün benzer miktarda yapmaya çalışın. Ağrınız, şişliğiniz ya da renk değişikliğiniz belirgin artarsa azaltın ve fizyoterapistinize haber verin. Bu hastalıkta ara ara ağrı alevlenmesi olağandır; tek başına hastalığın ilerlediği anlamına gelmez.</p>
      {ex_grid(["ka_touch", "ka_move", "ka_mirror", "ka_breath"], "ex four")}
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(KA_FAQ)}
      <p class="soft" style="margin-top:18px">Kırık sonrası dönem için <a href="el-bilegi-kirigi.html">el bileği kırığı sonrası</a>, ağrının nasıl oluştuğunu öğrenmek için <a href="agriyi-anlamak.html">ağrıyı anlamak</a> sayfasına bakabilirsiniz.</p>
    </div>
  </section>

  <section id="uyari">
    <div class="wrap">
      <h2>Ne zaman hekime başvurmalı?</h2>
      <p class="soft">Erken başvurmak önemlidir; erken tedavi yakınmaları azaltmaya yardım edebilir.</p>
      <p class="soft"><strong>Hemen acil servise gidin:</strong></p>
      <ul class="dots redflags">
        <li>Alçı, atel ya da sargı içindeyken ağrı veya şişlik artıyorsa, parmaklar morarıyor, soluyor, soğuyor, karıncalanıyor ya da uyuşuyorsa veya parmaklarınızı oynatamıyorsanız</li>
        <li>Kolda ya da bacakta birden başlayan soğukluk, solukluk ya da his kaybı varsa</li>
        <li>Ateş ya da titremeyle birlikte yayılan kızarıklık, sıcaklık veya akıntı varsa</li>
        <li>Nefes darlığı ya da göğüs ağrısı varsa (112)</li>
        <li>Kendinize zarar verme düşünceleriniz varsa: 112'yi arayın ya da en yakın acil servise gidin ve bunu bir yakınınıza söyleyin</li>
      </ul>
      <p class="soft"><strong>Beklemeden bir hekime başvurun:</strong></p>
      <ul class="dots redflags">
        <li>Baldırda ya da kolda yeni başlayan şişlik, sıcaklık ve ağrı varsa (aynı gün; damarda pıhtı olabilir)</li>
        <li>Deride su toplaması, açık yara ya da iltihap belirtisi varsa veya şişlik kolunuzu ya da bacağınızı kullanmanızı engelliyorsa</li>
        <li>Yaralanma ya da ameliyattan sonra ağrınız azalacağına artıyor, hafif dokunuş bile acıtıyorsa</li>
        <li>Elinizin ya da ayağınızın rengi, ısısı veya şişliği öbür taraftan farklıysa</li>
        <li>Ağrı uykunuzu, ruh hâlinizi ya da günlük işlerinizi bozuyorsa</li>
      </ul>
      {CTA_CARD("Süren el ya da ayak ağrınız", "kompleks bölgesel ağrı sendromu")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(KA_SRC)}
    </div>
  </section>
</main>'''

page("kompleks-bolgesel-agri-sendromu.html", "Kompleks Bölgesel Ağrı Sendromu",
     "Kırık ya da ameliyattan sonra geçmeyen yanıcı ağrı, renk değişikliği ve dokunmaya hassasiyet: kompleks bölgesel ağrı sendromu nedir, nasıl tanınır, neler yapılır?",
     "kompleks-bolgesel-agri-sendromu.html", NECK_CSS, KA_BODY, "",
     seo_title="Kompleks Bölgesel Ağrı Sendromu: Belirtiler ve Tedavi | İhsan Eren",
     condition="Kompleks bölgesel ağrı sendromu", faq_items=KA_FAQ)
