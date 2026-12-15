# -*- coding: utf-8 -*-
# TARSAL TÜNEL SENDROMU (Hastalık rehberi; bölge: ayak; 15 Aralık 2026). Kullanıcı seçimi. Arka (posterior) tarsal tünel; ön (anterior) tip ayrı bir durumdur.
# Egzersiz dozları tüketici sağlık sitelerinden (WebMD, GoodRx); klinik çalışmayla doğrulanmış doz yok (sayfada yazılı).

_ex2("tt_calf", "calf", "Duvarda baldır germe", "Ellerinizi duvara dayayın. Etkilenen bacağınız arkada, dizi düz ve topuğu yerde olsun. Baldırınızda hafif bir gerilme hissedene kadar öne doğru ilerleyin.", "20 saniye tutun, günde 3–5 kez")
_ex2("tt_towel", "towelst", "Havluyla ayak tabanı germe", "Oturun, bacağınızı öne uzatın. Ayağınızın ön kısmına bir havlu geçirip uçlarından tutun ve ayağınızı yavaşça kendinize doğru çekin. Uyuşma ya da yanma artarsa gerilimi azaltın.", "20 saniye tutun, günde 3–5 kez")
_ex2("tt_circle", "mt_circle", "Ayak bileği daireleri", "Oturarak ayağınızı yerden kaldırın. Ayak bileğinizle yavaş daireler çizin, sonra yönü değiştirin.", "Her yöne 5 daire, günde 2–3 kez")
_ex2("tt_heel", "heel", "Topuk yükseltme", "Bir tezgâha ya da sağlam bir sandalyeye tutunun. Topuklarınızı yavaşça kaldırın, kısa süre bekleyin ve yavaşça indirin.", "5 saniye tutun, 15 tekrar, günde 2 set")
_ex2("tt_sls", "sls", "Tek ayak üzerinde denge", "Tezgâhın yanında, gerektiğinde tutunabileceğiniz biçimde tek ayağınızın üzerinde durun. Ayağınızda his kaybı varsa bu hareketi yanınızda biri varken yapın.", "10–15 saniye ile başlayın, 2–3 tekrar")

TT_FAQ = [
    ("Topuk dikeninden (plantar fasiit) farkı ne?", "Plantar fasiitte ağrı genellikle topuktadır, sabah ilk adımlarda en şiddetlidir ve hareket ettikçe hafifler. Tarsal tünelde ise ayak tabanında yanma, karıncalanma ve uyuşma öne çıkar; uzun yürümekle, ayakta durmakla ya da geceleri artabilir. İkisi birbirine benzeyebileceği için muayene gerekir."),
    ("EMG normal çıktı; yine de tarsal tünel olabilir mi?", "Olabilir. Sinir iletim testlerinde yanlış negatif sonuç sık görülür; normal sonuç tanıyı dışlamaz. Tanı öykü, muayene ve testlerin birlikte değerlendirilmesiyle konur."),
    ("İki ayağım da yanıyor; tarsal tünel mi?", "Tarsal tünel genellikle tek ayakta görülür. İki ayakta birden başlayan, çorap giymiş gibi yayılan yanma ve uyuşma daha çok diyabetik nöropati gibi yaygın sinir hastalıklarını düşündürür. Bu durumda hekiminize başvurun; kan şekeri gibi tetkikler istenebilir."),
    ("Ameliyatın başarısı ne kadar?", "Araştırmalarda iyi sonuç oranı %44 ile %96 arasında çok değişiyor ve bu çalışmaların çoğu karşılaştırma grubu olmayan hasta serileri. Nedeni belli olan, erken tanı konan ve belirtileri kısa süredir devam eden kişilerde sonuç daha iyi olabilir. Komplikasyonu bildiren çalışmalarda oran yaklaşık onda birdir."),
    ("Egzersizle geçer mi?", "Bazı kişilerde ameliyatsız tedaviyle belirtiler geçer, ama ne kadar sürede geçeceğine dair güvenilir bir rakam yok. İki küçük çalışmada sinir kaydırma egzersizleri bazı belirtileri iyileştirdi: 28 kişilik çalışmada dokunma duyusu, 40 kişilik çalışmada ağrı ve işlev. Bu hareketleri önce bir fizyoterapistten öğrenmek daha güvenlidir."),
]

TT_SRC = [
    "StatPearls. " + ext("https://www.statpearls.com/point-of-care/29876", "Tarsal tunnel syndrome") + ". Güncelleme: 24 Mayıs 2026.",
    "Kent Community Health NHS Foundation Trust. " + ext("https://www.kentcht.nhs.uk/leaflet/tarsal-tunnel-syndrome-2/", "Tarsal tunnel syndrome") + ". Mart 2025.",
    "American College of Foot and Ankle Surgeons (FootHealthFacts). " + ext("https://www.foothealthfacts.org/conditions/tarsal-tunnel-syndrome", "Tarsal tunnel syndrome") + ".",
    "Rodríguez-Merchán EC, Moracia-Ochagavía I. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC8693231", "Tarsal tunnel syndrome: current rationale, indications and results") + ". EFORT Open Rev. 2021;6(12):1140–1147.",
    "Antoniadis G, Scheglmann K. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC2697008", "Posterior tarsal tunnel syndrome: diagnosis and treatment") + ". Dtsch Arztebl Int. 2008;105(45):776–781.",
    "Haq II, Banerjee AA, Arshad Z, Iqbal AM, Bhatia M. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC11296061/", "The management of tarsal tunnel syndrome: a scoping review") + ". J Clin Orthop Trauma. 2024;54:102489.",
    "Vij N, Kaley HN, Robinson CL, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC9445176", "Clinical results following conservative management of tarsal tunnel syndrome compared with surgical treatment: a systematic review") + ". Orthop Rev (Pavia). 2022;14(3):37539.",
    "Kavlak Y, Uygur F. " + ext("https://search.pedro.org.au/search-results/record-detail/29748", "Effects of nerve mobilization exercise as an adjunct to the conservative treatment for patients with tarsal tunnel syndrome") + ". J Manipulative Physiol Ther. 2011;34(7):441–448.",
    "Leblebicier M, Yaman F, Saraçoğlu İ, Ozkaya D. " + ext("https://avesis.ksbu.edu.tr/yayin/b37764af-97a0-4f55-b958-936a8a46cae7/the-effects-of-tibial-nerve-mobilization-in-patients-with-tarsal-tunnel-syndrome-a-randomized-controlled-trial", "The effects of tibial nerve mobilization in patients with tarsal tunnel syndrome: a randomized controlled trial") + ". Eur J Integr Med. 2022;56:102201.",
    "American Association of Neuromuscular and Electrodiagnostic Medicine. " + ext("https://www.aanem.org/clinical-practice-resources/guidelines/guideline/usefulness-of-edx-techniques-in-the-evaluation-of-suspected-tarsal-tunnel-syndrome", "Usefulness of electrodiagnostic techniques in the evaluation of suspected tarsal tunnel syndrome") + ". Yeniden onay: Ekim 2025.",
    "NHS. " + ext("https://www.nhs.uk/symptoms/foot-pain/pain-in-the-bottom-of-the-foot/", "Pain in the bottom of the foot") + ". 11 Eylül 2025.",
    "APTA ChoosePT. " + ext("https://www.choosept.com/guide/physical-therapy-guide-tarsal-tunnel-syndrome", "Physical therapy guide to tarsal tunnel syndrome") + ". 8 Mayıs 2023.",
    "Kaiser Permanente. " + ext("https://healthy.kaiserpermanente.org/health-wellness/health-encyclopedia/he.tarsal-tunnel-syndrome-care-instructions.acg5889", "Tarsal tunnel syndrome: care instructions") + ". 9 Haziran 2026. Patient.info. " + ext("https://patient.info/doctor/orthopaedics/tarsal-tunnel-syndrome", "Tarsal tunnel syndrome") + ". 30 Aralık 2024.",
    "NHS. " + ext("https://www.nhs.uk/conditions/deep-vein-thrombosis-dvt/", "DVT (deep vein thrombosis)") + ". 30 Nisan 2026.",
    "WebMD. " + ext("https://webmd.com/pain-management/carpal-tunnel/exercises-tarsal-tunnel-syndrome", "Exercises for tarsal tunnel syndrome") + ". 1 Ekim 2025. GoodRx. " + ext("https://www.goodrx.com/well-being/movement-exercise/tarsal-tunnel-syndrome-exercises", "Tarsal tunnel syndrome exercises") + ".",
]

TT_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Hastalık rehberi</p>
    <h1>Tarsal tünel sendromu</h1>
    <p class="lede">Ayak bileğinizin iç yanından, ayak tabanının hissini taşıyan bir sinir geçer. Bu sinir dar bir kanalda sıkışınca ayak tabanında yanma, karıncalanma ve uyuşma başlayabilir; el bileğindeki karpal tünelin ayaktaki benzeridir. Topuk dikeni ve diyabetik nöropatiyle karışabilir. Bu rehber nasıl ayırt edildiğini, tedavi seçeneklerini ve evde beş egzersizi anlatıyor.</p>
    <p class="meta">Son güncelleme: 15 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>Yanma, uyuşma</b><span>Ayak tabanında; uzun yürüyünce, ayakta durunca ya da geceleri artabilir</span></div>
        <div class="stat"><b>~%80</b><span>Sinire neyin bastığının bulunabildiği olguların yaklaşık oranı</span></div>
        <div class="stat"><b>Kesin test yok</b><span>Sinir testi normal çıksa bile tanı dışlanmaz</span></div>
        <div class="stat"><b>%44–96</b><span>Ameliyatta bildirilen başarı oranı; çalışmalar arasında çok değişiyor</span></div>
      </div>
      {g_toc([("nedir", "Nedir?"), ("fark", "Benzer hastalıklar"), ("tani", "Tanı"), ("tarihce", "Kısa tarihi"), ("tedavi", "Tedavi"), ("egzersizler", "Egzersizler"), ("sss", "Sorular"), ("uyari", "Uyarı işaretleri")])}
    </div>
  </section>

  <section id="nedir">
    <div class="wrap two">
      <div>
        <h2>Nedir, ne hissedilir?</h2>
        <p class="soft">Tibial sinir, ayak bileğinin iç yanındaki çıkıntının arkasında, kemik ile bir bağ bandı arasındaki tarsal tünelden geçer. Bu tünelde sıkışmasına tarsal tünel sendromu denir.</p>
        <ul class="dots">
          <li>Ayak tabanında ağrı, yanma ve karıncalanma, bazen uyuşma</li>
          <li>Elektrik çarpması gibi bir his</li>
          <li>Uzun yürüyünce, ayakta durunca, etkinlikten sonra ya da geceleri artma</li>
          <li>İlerlediğinde ayak kaslarında zayıflama ve parmaklarda pençeleşme</li>
        </ul>
      </div>
      <div>
        <h2>Neden olur?</h2>
        <ul class="dots">
          <li>Ayak bileği burkulması ya da kırığı gibi yaralanmalar</li>
          <li>Tünelin içinde yer kaplayan ganglion kisti ya da genişlemiş damarlar</li>
          <li>Kireçlenme, kiriş kılıfı iltihabı, romatoid artrit</li>
          <li>Düztabanlık</li>
          <li>Diyabet, tiroidin az çalışması ve gut gibi hastalıklar</li>
        </ul>
        <p class="soft">Yaklaşık beş kişiden birinde neden bulunamaz. Ne sıklıkta görüldüğü tam olarak bilinmiyor; kadınlarda yaklaşık üç kat daha sıktır.</p>
      </div>
    </div>
  </section>

  <section id="fark">
    <div class="wrap">
      <h2>Ayak tabanı ağrısında ipuçları</h2>
      <div class="kinds">
        <div class="kind"><h3>Tarsal tünel</h3><dl><dt>İpucu</dt><dd>Tabanda yanma ve uyuşma, genellikle tek ayakta; bileğin iç yanına hafifçe vurunca ayağa yayılan karıncalanma olabilir.</dd></dl></div>
        <div class="kind"><h3>Topuk dikeni (plantar fasiit)</h3><dl><dt>İpucu</dt><dd>Topukta, sabah ilk adımlarda saplanan ağrı. <a href="topuk-dikeni.html">Topuk dikeni</a> rehberi.</dd></dl></div>
        <div class="kind"><h3>Morton nöroması</h3><dl><dt>İpucu</dt><dd>Üçüncü ve dördüncü parmak arasında batma, yanma; ayakkabının içinde çakıl varmış hissi. <a href="morton-noromasi.html">Morton nöroması</a> rehberi.</dd></dl></div>
        <div class="kind"><h3>Diyabetik nöropati</h3><dl><dt>İpucu</dt><dd>Genellikle iki ayakta birden başlayan uyuşma ve yanma; o da geceleri artabilir. <a href="diyabetik-noropati.html">Diyabetik nöropati</a> rehberi.</dd></dl></div>
        <div class="kind"><h3>Belden gelen sinir ağrısı</h3><dl><dt>İpucu</dt><dd>Belden ya da kalçadan bacağa inen ağrı eşlik edebilir. <a href="bel-fitigi.html">Bel fıtığı ve siyatik</a> rehberi.</dd></dl></div>
      </div>
    </div>
  </section>

  <section id="tani">
    <div class="wrap">
      <h2>Tanı nasıl konur?</h2>
      <p class="soft">Tarsal tüneli güvenle gösteren tek bir test yoktur. Hekim, bileğin iç yanında sinirin üzerine hafifçe vurur (Tinel testi); karıncalanma ayağa yayılırsa test pozitiftir. Testin hastalığı yakalama oranı çalışmalara göre %25 ile %75 arasında değişir. Sinir iletim testi tanıyı destekleyebilir, ama normal çıkması dışlamaz. MR, tünelde kist gibi yer kaplayan bir oluşum olup olmadığını göstermede yararlıdır.</p>
    </div>
  </section>

  <section id="tarihce">
    <div class="wrap">
      <p class="eyebrow">Geçmişten bugüne</p>
      <h2>Tarsal tünel sendromunun kısa tarihi</h2>
      {g_tl([("1960", "Kopell ve Thompson hastalığın belirtilerini tanımladı."), ("1962", "Keck, yayımladığı olguda “tarsal tünel sendromu” adını kullandı; aynı yıl Lam da kendi olgusunu bildirdi."), ("2011", "28 kişilik bir çalışmada, tedaviye eklenen sinir kaydırma egzersizleri dokunma duyusunu iyileştirdi; ağrıda ek fark görülmedi."), ("2022", "40 kişilik bir çalışmada ev egzersizine eklenen sinir kaydırma, ağrıyı ve işlevi tek başına ev egzersizinden daha çok iyileştirdi."), ("2024", "Bir derleme, ameliyat sonuçlarının çoğunlukla karşılaştırma grubu olmayan hasta serilerine dayandığını gösterdi.")])}
    </div>
  </section>

  <section id="tedavi">
    <div class="wrap">
      <p class="eyebrow">Tedavi</p>
      <h2>Neler yapılabilir?</h2>
      <div class="kinds">
        <div class="kind"><h3>Yükü azaltmak</h3><dl><dt>Dinlenme</dt><dd>Belirtileri artıran etkinlikleri bir süre azaltabilirsiniz.</dd><dt>Soğuk uygulama</dt><dd>Bir beze sarılı buz paketi 10–20 dakika uygulanabilir. Ayağınızda his kaybı ya da dolaşım sorunu varsa önce hekiminize danışın; deri farkında olmadan zarar görebilir.</dd></dl></div>
        <div class="kind"><h3>Ayakkabı ve tabanlık</h3><dl><dt>Destek</dt><dd>Kavsi destekleyen ayakkabı ve tabanlık belirtileri azaltabilir; bazı kişilerde ise tabanlık belirtileri artırabilir, artarsa kullanmayı bırakıp fizyoterapistinize danışın. Bir NHS broşürü dümdüz ayakkabı yerine alçak (yaklaşık 2 cm) topuklu ayakkabı öneriyor.</dd></dl></div>
        <div class="kind"><h3>Fizyoterapi</h3><dl><dt>İçerik</dt><dd>Baldır germe, ayak kaslarını güçlendirme, denge ve sinir kaydırma egzersizleri. Sinir kaydırmanın kanıtı iki küçük çalışmaya dayanıyor; umut verici ama zayıf.</dd></dl></div>
        <div class="kind"><h3>Kortizon iğnesi</h3><dl><dt>Araştırmalar</dt><dd>Şişliği azaltmak için seçenekler arasında sayılır; ancak riskleri ve sınırlı başarısı nedeniyle tekrarlanması önerilmez. Karar hekiminizindir.</dd></dl></div>
        <div class="kind"><h3>Ameliyat</h3><dl><dt>Ne zaman?</dt><dd>Ameliyatsız tedavi yeterli olmadığında ya da sinire basan belirgin bir neden olduğunda düşünülür. Ağrının öne çıktığı durumlarda ameliyatsız tedavi altı aya kadar denenebilir.</dd><dt>Kanıt</dt><dd>2024 derlemesinde, çoğu ameliyat edilen olguların yaklaşık dörtte üçünde sonuç iyi ya da çok iyiydi; komplikasyonu bildiren çalışmalarda oran yaklaşık %11'di. Çalışmaların çoğu karşılaştırma grubu içermiyordu.</dd></dl></div>
      </div>
    </div>
  </section>

  <section id="egzersizler">
    <div class="wrap">
      <p class="eyebrow">Evde egzersiz</p>
      <h2>Ayak ve ayak bileği için beş egzersiz</h2>
      <p class="soft">Tarsal tünele özgü, araştırmayla kesinleşmiş bir egzersiz dozu yok; buradaki süreler genel sağlık kaynaklarından alındı. Hareketler ağrı yapmamalı. Yanma ya da uyuşma artarsa hareketi bırakın ve fizyoterapistinize danışın.</p>
      {ex_grid(["tt_calf", "tt_towel", "tt_circle", "tt_heel", "tt_sls"])}
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(TT_FAQ)}
    </div>
  </section>

  <section id="uyari">
    <div class="wrap">
      <h2>Ne zaman hekime başvurmalı?</h2>
      <p class="soft">Erken tanı önemlidir; tedavi edilmeyen sıkışma sinirde kalıcı hasar bırakabilir.</p>
      <p class="soft"><strong>Hemen acil servise gidin:</strong></p>
      <ul class="dots redflags">
        <li>Ayakta aniden başlayan soğukluk, solukluk ya da renk değişikliği</li>
        <li>Bir yaralanmadan sonra ayağınızın üzerine basamıyorsanız ya da ayağın şekli değiştiyse</li>
        <li>Bel ya da bacak ağrısıyla birlikte idrar ya da dışkı kontrolünde değişiklik veya kasık ve makat çevresinde uyuşma</li>
        <li>Baldırda şişlik, ağrı ve kızarıklıkla birlikte nefes darlığı ya da göğüs ağrısı (112)</li>
      </ul>
      <p class="soft"><strong>Beklemeden bir hekime başvurun:</strong></p>
      <ul class="dots redflags">
        <li>Tek baldırda yeni başlayan şişlik, ağrı, sıcaklık ya da renk değişikliği: damarda pıhtı olabilir (aynı gün)</li>
        <li>Ayakta yeni başlayan ya da artan güçsüzlük veya his kaybı</li>
        <li>Birkaç haftadır süren yanma, karıncalanma ya da uyuşma</li>
        <li>Diyabetiniz varsa ayakta yeni bir yara, kızarıklık, sıcaklık ya da şişlik (aynı gün)</li>
      </ul>
      {CTA_CARD("Ayak ağrınız", "tarsal tünel sendromu")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(TT_SRC)}
    </div>
  </section>
</main>'''

page("tarsal-tunel-sendromu.html", "Tarsal Tünel Sendromu",
     "Ayak tabanında yanma ve uyuşma: tarsal tünel sendromu nedir, topuk dikeni ve diyabetik nöropatiden nasıl ayrılır? Tanı, tedavi, beş egzersiz ve uyarı işaretleri.",
     "tarsal-tunel-sendromu.html", NECK_CSS, TT_BODY, "",
     seo_title="Tarsal Tünel Sendromu: Ayak Tabanında Yanma ve Uyuşma | İhsan Eren",
     condition="Tarsal tünel sendromu", faq_items=TT_FAQ)
