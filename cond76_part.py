# -*- coding: utf-8 -*-
# TORASİK ÇIKIŞ SENDROMU (Hastalık rehberi; bölge: omuz; 15 Aralık 2026). Kullanıcı seçimi.
# Kaynaklar: NHS (11 Kasım 2026), Mayo (20 Mayıs 2026), AAOS OrthoInfo, SVS 2016, Dengler 2022 (EANS ve Dtsch Arztebl), Cochrane 2014, STOPNTOS 2022,
# O'Sullivan 2026 kapsam derlemesi, Lim 2021, Balderman 2019. Egzersiz dozları: OrthoInfo ve Kaiser (hasta broşürü; kanıt zayıf, sayfada yazılı).

SV["tos_corner"] = fig(GRD +
    '<path class="obj" d="M94 112 V10"/>'
    f'<g>{anim_t("0 0;6 0;0 0")}<circle class="hd" cx="71" cy="26" r="8"/></g>'
    f'<path class="fig" d="M44 112 L54 76 L67 42">{anim_d("M44 112 L54 76 L67 42;M44 112 L57 76 L73 42;M44 112 L54 76 L67 42")}</path>'
    f'<path class="fig" d="M58 112 L54 76">{anim_d("M58 112 L54 76;M58 112 L57 76;M58 112 L54 76")}</path>'
    f'<path class="fig hl" d="M67 42 L80 50 L91 44">{anim_d("M67 42 L80 50 L91 44;M73 42 L82 53 L91 44;M67 42 L80 50 L91 44")}</path>',
    "Köşede göğüs germe")
EXT["tos_corner"] = ("Köşede göğüs germe", "Bir oda köşesine dönük, köşeden yaklaşık 30 cm geride durun. Ellerinizi omuz hizasında iki duvara koyun. Göğsünüzde hafif bir gerilme hissedene kadar köşeye doğru eğilin.", "5 saniye tutun, 10 tekrar, günde 2 kez")
_ex2("tos_side", "side", "Boynu yana eğme", "Dik oturun. Sol elinizi başınızın üzerine koyun, sağ elinizi arkanıza alın. Başınızı sol omzunuza doğru yavaşça eğin; boynunuzun sağ yanında hafif bir gerilme hissedin. Sonra diğer yana geçin. Başınızı elinizle kuvvetle çekmeyin.", "5 saniye tutun, her yana 10 tekrar, günde 2 kez")
_ex2("tos_shrug", "ly_shrug", "Omuz yuvarlama", "Ayakta ya da oturarak omuzlarınızı yukarı kaldırın, geriye alın ve aşağı indirin; yavaş bir daire çizin.", "10 tekrar, günde 2 kez")
_ex2("tos_chin", "chin", "Çene içe çekme", "Başınızı eğmeden, gözleriniz karşıdayken başınızı düz bir çizgide geriye çekin. Çeneniz yere paralel kalsın.", "5 saniye tutun, 10 tekrar, günde 2 kez")
_ex2("tos_scap", "scap", "Kürek kemiği sıkıştırma", "Dik oturun ya da durun. Omuzlarınızı kaldırmadan kürek kemiklerinizi aşağıya ve birbirine doğru sıkıştırın.", "6 saniye tutun, 8–12 tekrar")

TOS_FAQ = [
    ("Torasik çıkış sendromu boyun fıtığından nasıl ayrılır?", "İkisi de boyunda ağrı, kolda uyuşma ve güçsüzlük yapabilir ve birbiriyle karışabilir. Boyun fıtığında belirtiler çoğunlukla sıkışan sinir kökünün bölgesini izler; torasik çıkış sendromunda ise sıklıkla yüzük parmağı ile serçe parmak etkilenir ve yakınmalar kol yukarıdayken artabilir. Ayrım için muayene, gerektiğinde boyun MR'ı ve sinir iletim testleri kullanılır."),
    ("Tanı için tek bir test var mı?", "Hayır. Tanı öykü, muayene ve benzer hastalıkların dışlanmasıyla konur. Kolu belirli pozisyonlarda tutarak yapılan muayene testleri sağlıklı kişilerde de pozitif çıkabilir; EMG ise normal çıkabilir. Bu yüzden tek bir teste dayanarak tanı konmaz."),
    ("Ameliyat gerekir mi?", "Çoğu kişide gerekmez; sinir tipinde ilk adım genellikle fizyoterapidir. 2022'de yayımlanan, 50 kişilik bir çalışmada ameliyatsız tedaviden yarar görmemiş kişilerde ameliyat, 3. ayda işlevi ameliyatsız tedaviyi sürdürmekten daha çok düzeltti. Üç aydan sonra ameliyatsız gruptakilerin tümü de ameliyat istedi; bu yüzden çalışma iki yolun uzun vadeli sonucunu karşılaştıramıyor. Çalışma küçüktü, tek merkezde yapıldı ve katılımcılar hangi tedaviyi aldığını biliyordu. Damar tiplerinde tedavi farklıdır ve damar cerrahisi değerlendirmesi gerekir."),
    ("Ne kadar sürede düzelir?", "Kesin bir süre vermek zor. Derleme yazılarında en sık önerilen fizyoterapi süresi 6 aydır; bazı uzmanlar 8–12 haftada yarar görülmezse seçeneklerin yeniden değerlendirilmesini önerir. Bir uzmanlık merkezinde, 6 haftalık fizyoterapi sonunda 150 hastanın 40'ı yalnızca fizyoterapiyle yeterince düzeldi. Bu tek merkezin sonucudur; sizin seyriniz farklı olabilir."),
    ("Kolum birden şişti ve morardı; bekleyebilir miyim?", "Hayır. Kolda ani şişme ve renk değişikliği, koltuk altındaki toplardamarda pıhtı olduğunu gösterebilir. Hemen acil servise gidin. Buna nefes darlığı ya da göğüs ağrısı eklenirse 112'yi arayın."),
]

TOS_SRC = [
    "NHS. " + ext("https://www.nhs.uk/conditions/thoracic-outlet-syndrome/", "Thoracic outlet syndrome") + ". Son gözden geçirme: 11 Kasım 2026.",
    "Mayo Clinic. " + ext("https://www.mayoclinic.org/health/thoracic-outlet-syndrome/DS00800", "Thoracic outlet syndrome") + ". 20 Mayıs 2026.",
    "American Academy of Orthopaedic Surgeons (OrthoInfo). " + ext("https://www.orthoinfo.org/diseases--conditions/thoracic-outlet-syndrome/", "Thoracic outlet syndrome") + ".",
    "Cleveland Clinic. " + ext("https://my.clevelandclinic.org/health/diseases/17553-thoracic-outlet-syndrome-tos", "Thoracic outlet syndrome (TOS)") + ". 18 Ağustos 2026.",
    "Dengler NF, Pedro MT, Kretschmer T, Heinen C, Rosahl SK, Antoniadis G. " + ext("https://di.aerzteblatt.de/int/archive/article/228158", "Neurogenic thoracic outlet syndrome—presentation, diagnosis, and treatment") + ". Dtsch Arztebl Int. 2022;119:735–742.",
    "Dengler NF, Ferraresi S, Rochkind S, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC9514726", "Thoracic outlet syndrome part I: systematic review of the literature and consensus") + ". Neurosurgery. 2022;90(6):653–667.",
    "Society for Vascular Surgery. " + ext("https://vascular.org/news-advocacy/jvs-publishes-first-ever-tos-reporting-standards", "JVS publishes first-ever TOS reporting standards") + ". 2016.",
    "Povlsen B, Hansson T, Povlsen SD. " + ext("https://www.cochrane.org/evidence/CD007218_treatment-thoracic-outlet-syndrome", "Treatment for thoracic outlet syndrome") + ". Cochrane Database Syst Rev. 2014;(11):CD007218.",
    "Goeteyn J, Pesser N, Houterman S, et al. " + ext("https://cris.maastrichtuniversity.nl/en/publications/surgery-versus-continued-conservative-treatment-for-neurogenic-th/", "Surgery versus continued conservative treatment for neurogenic thoracic outlet syndrome: the first randomised clinical trial (STOPNTOS trial)") + ". Eur J Vasc Endovasc Surg. 2022;64(1):119–127.",
    "O'Sullivan J, Rushton C, Bateman M, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC12875897/", "Physical assessment and rehabilitation for neurogenic thoracic outlet syndrome (NTOS): a scoping review") + ". Hand Ther. 2026.",
    "Balderman J, et al. " + ext("https://profiles.wustl.edu/en/publications/physical-therapy-management-surgical-treatment-and-patient-report/", "Physical therapy management, surgical treatment, and patient-reported outcomes measures in a prospective observational cohort of patients with neurogenic thoracic outlet syndrome") + ". J Vasc Surg. 2019;70(3):832–841.",
    "Lim C, Kavousi Y, Lum YW, Christo PJ. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC8502052", "Evaluation and management of neurogenic thoracic outlet syndrome with an overview of surgical approaches: a comprehensive review") + ". J Pain Res. 2021;14:3085–3095.",
    "Nord KM, et al. " + ext("https://pure.psu.edu/en/publications/false-positive-rate-of-thoracic-outlet-syndrome-diagnostic-maneuv/", "False positive rate of thoracic outlet syndrome diagnostic maneuvers") + ".",
    "Kaiser Permanente. " + ext("https://healthy.kaiserpermanente.org/health-wellness/health-encyclopedia/he.thoracic-outlet-syndrome-exercises.zp4453", "Thoracic outlet syndrome: exercises") + ". 24 Eylül 2026.",
    "Urschel HC Jr, Kourlis H Jr. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC1849872", "Thoracic outlet syndrome: a 50-year experience at Baylor University Medical Center") + ". Proc (Bayl Univ Med Cent). 2007;20(2):125–135.",
    "Gharagozloo F, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC8575845", "Robotic first rib resection for thoracic outlet syndrome") + ". J Thorac Dis. 2021;13(10):6141–6154.",
]

TOS_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Hastalık rehberi</p>
    <h1>Torasik çıkış sendromu</h1>
    <p class="lede">Boyundan kola giden sinirler ve damarlar, köprücük kemiği ile ilk kaburga arasındaki dar bir geçitten geçer. Bu geçitte sıkıştıklarında boyunda, omuzda ve kolda ağrı, parmaklarda uyuşma ya da kolda şişme görülebilir. Seyrek bir durumdur, boyun fıtığı ve karpal tünelle kolayca karışır ve çoğu kişide ameliyat gerekmez. Bu rehber türlerini, tanının neden zor olduğunu, neyin işe yaradığını, evde beş egzersizi ve hiç beklenmemesi gereken belirtileri anlatıyor.</p>
    <p class="meta">Son güncelleme: 15 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>3 tür</b><span>Sinir, toplardamar ve atardamar sıkışması; büyük çoğunluğu sinir tipidir</span></div>
        <div class="stat"><b>2–3 / 100.000</b><span>Sinir tipinde yılda yeni tanı alan kişi sayısı; seyrek görülür</span></div>
        <div class="stat"><b>Tek test yok</b><span>Tanı muayeneyle ve benzer hastalıklar dışlanarak konur</span></div>
        <div class="stat"><b>Ani şişlik = acil</b><span>Kolda birden şişme ve morarma damarda pıhtı belirtisi olabilir</span></div>
      </div>
      {g_toc([("nedir", "Nedir?"), ("turler", "Üç türü"), ("tani", "Tanı"), ("fark", "Benzer hastalıklar"), ("tarihce", "Kısa tarihi"), ("tedavi", "Tedavi"), ("egzersizler", "Egzersizler"), ("sss", "Sorular"), ("uyari", "Uyarı işaretleri")])}
    </div>
  </section>

  <section id="nedir">
    <div class="wrap two">
      <div>
        <h2>Nedir?</h2>
        <p class="soft">Üst kaburgaların yakınındaki sinirlerin ya da damarların sıkışmasıdır. Üç yapı etkilenebilir: kola giden sinir ağı (brakiyal pleksus), köprücük altı toplardamarı ve köprücük altı atardamarı. Belirtiler hangi yapının sıkıştığına göre değişir.</p>
        <p class="soft">Kadınlarda erkeklere göre üç kattan fazla sık tanı konur.</p>
      </div>
      <div>
        <h2>Neden olur?</h2>
        <ul class="dots">
          <li>Doğuştan fazladan bir boyun kaburgası ya da farklı biçimde gelişmiş ilk kaburga</li>
          <li>Boyun ya da omuz yaralanması, örneğin bir kaza</li>
          <li>Kolu tekrarlı ve zorlayıcı biçimde kullanmak; beyzbolcu ve yüzücü gibi sporcularda daha sık görülebilir</li>
        </ul>
      </div>
    </div>
  </section>

  <section id="turler">
    <div class="wrap">
      <h2>Üç türü, üç farklı tablo</h2>
      <div class="kinds">
        <div class="kind"><h3>Sinir tipi (nörojenik)</h3><dl><dt>Ne hissedilir?</dt><dd>Boyunda, omuzda, kolda ya da elde belirsiz, sızlayan ağrı; kolda ya da parmaklarda, sıklıkla yüzük ve serçe parmakta uyuşma ve karıncalanma; kolda çabuk yorulma ya da güçsüzlük.</dd><dt>Ne sıklıkta?</dt><dd>En sık görülen türdür; hasta kaynaklarında yaklaşık %95 denir, bir derlemede oran çalışmalara göre %39 ile %95 arasında değişiyor.</dd></dl></div>
        <div class="kind"><h3>Toplardamar tipi (venöz)</h3><dl><dt>Ne hissedilir?</dt><dd>Kolda şişme, ağırlık ve ağrı; kol, el ya da omuz derisinde mavi, gri ya da mor renk.</dd><dt>Neden önemli?</dt><dd>Toplardamarda pıhtı oluşabilir; bu yüzden acil değerlendirme gerekir.</dd></dl></div>
        <div class="kind"><h3>Atardamar tipi (arteriyel)</h3><dl><dt>Ne hissedilir?</dt><dd>Soğuk, soluk parmaklar ya da el; elde ağrı, zayıf nabız; köprücük kemiğinin yakınında nabız gibi atan bir şişlik.</dd><dt>Neden önemli?</dt><dd>En seyrek türdür, ama elin kan dolaşımını bozabilir; acil değerlendirme gerekir.</dd></dl></div>
      </div>
    </div>
  </section>

  <section id="tani">
    <div class="wrap">
      <h2>Tanı neden zor?</h2>
      <p class="soft">Torasik çıkış sendromunu tek başına gösteren bir test yoktur. Damar Cerrahisi Derneği (SVS) 2016'da sinir tipi için dört ölçüt tanımladı; tanı için üçünün karşılanması beklenir: geçidin çevresinde ağrı ve hassasiyet, sinir basısına uyan bulgular, başka bir hastalığın belirtileri daha iyi açıklamaması ve boyundaki skalen kasa yapılan deneme iğnesine yanıt.</p>
      <div class="kinds">
        <div class="kind"><h3>Kol pozisyonu testleri</h3><dl><dt>Sınırı</dt><dd>Kolu kaldırarak ya da başı çevirerek yapılan testler yanıltabilir: bir derlemede duyarlılıkları %72, özgüllükleri %53 bulundu. Yani hastalığı olmayan birçok kişide de pozitif çıkabilir.</dd></dl></div>
        <div class="kind"><h3>EMG ve sinir iletimi</h3><dl><dt>Ne işe yarar?</dt><dd>Normal çıkabilir; normal sonuç hastalığı dışlamaz. Asıl yararı karpal tünel ve kübital tünel gibi benzer sorunları ayırmaktır.</dd></dl></div>
        <div class="kind"><h3>Görüntüleme</h3><dl><dt>Ne aranır?</dt><dd>Röntgen fazladan kaburga gibi kemik farklılıklarını, boyun MR'ı boyun fıtığını, ultrason ise damar sıkışmasını ve pıhtıyı araştırmak için istenir.</dd></dl></div>
      </div>
    </div>
  </section>

  <section id="fark">
    <div class="wrap">
      <h2>Hangi hastalıklarla karışır?</h2>
      <ul class="tx">
        <li><b>Boyun fıtığı</b><span>Belirtiler çoğunlukla tek bir sinir kökünün bölgesini izler. <a href="boyun-fitigi.html">Boyun fıtığı</a> rehberine bakabilirsiniz.</span></li>
        <li><b>Karpal tünel</b><span>Uyuşma daha çok başparmak, işaret ve orta parmaktadır, geceleri artar. <a href="karpal-tunel-sendromu.html">Karpal tünel</a> rehberi.</span></li>
        <li><b>Kübital tünel</b><span>Yüzük ve serçe parmak burada da uyuşur; ama sıkışma dirseğin iç yanındadır. <a href="kubital-tunel-sendromu.html">Kübital tünel</a> rehberi.</span></li>
        <li><b>Omuz kirişi sorunları</b><span>Ağrı daha çok kolu kaldırınca omzun dış yüzündedir. <a href="rotator-manset-yirtigi.html">Rotator manşet yırtığı</a> rehberi.</span></li>
      </ul>
    </div>
  </section>

  <section id="tarihce">
    <div class="wrap">
      <p class="eyebrow">Geçmişten bugüne</p>
      <h2>Torasik çıkış sendromunun kısa tarihi</h2>
      {g_tl([("1818", "Cooper, köprücük altı atardamarı üzerindeki basıyı anlattı."), ("1861", "Coote, fazladan bir boyun kaburgasını ameliyatla çıkardı."), ("1956", "Peet “torasik çıkış sendromu” adını kullandı."), ("1966", "Roos, ilk kaburganın koltuk altından çıkarıldığı yöntemi bildirdi."), ("2016", "Damar Cerrahisi Derneği tanı ve raporlama ölçütlerini yayımladı."), ("2022", "Sinir tipinde ameliyatı ameliyatsız tedaviyle karşılaştıran STOPNTOS çalışması yayımlandı.")])}
    </div>
  </section>

  <section id="tedavi">
    <div class="wrap">
      <p class="eyebrow">Tedavi</p>
      <h2>Neler yapılabilir?</h2>
      <div class="kinds">
        <div class="kind"><h3>Fizyoterapi</h3><dl><dt>Sinir tipinde ilk adım</dt><dd>Programlarda en sık boyun yanı ve göğüs kaslarını germe, kürek kemiği çevresini güçlendirme, duruş ve günlük etkinlikleri düzenleme yer alır. En iyi egzersiz ve doz belli değildir: 2026 tarihli bir derlemeye göre bu bileşenlerin çoğu tek tek sınanmamıştır.</dd><dt>Dikkat</dt><dd>Bazı uzmanlar sinir kaydırma ve ağır dirençli egzersizlerin belirtileri artırabileceği konusunda uyarıyor; bunları fizyoterapistinizle birlikte deneyebilirsiniz.</dd></dl></div>
        <div class="kind"><h3>İğneler</h3><dl><dt>Botulinum toksini</dt><dd>Cochrane derlemesinde (2014) orta düzeyde kanıta göre ağrı ve işlevde plasebodan belirgin üstün bulunmadı.</dd><dt>Deneme iğnesi</dt><dd>Skalen kasa yapılan lokal anestezik, tanıya ve ameliyattan yarar görme olasılığını tahmin etmeye yardım edebilir.</dd></dl></div>
        <div class="kind"><h3>Ameliyat</h3><dl><dt>Ne zaman?</dt><dd>Sinir tipinde, ameliyatsız tedaviden yarar görmeyen ve günlük yaşamı belirgin etkilenen kişilerde düşünülür. Elde güçsüzlük ya da kas erimesi varsa fizyoterapinin sonucu beklenmez; hızla değerlendirilmesi gerekir.</dd><dt>Kanıt</dt><dd>Cochrane (2014) ameliyatın hiç tedavi olmamaktan iyi olduğunu gösteren randomize çalışma bulamadı. 50 kişilik STOPNTOS çalışmasında (2022) 3. ayda işlev puanı ameliyat grubunda daha iyiydi; sonrasında ameliyatsız gruptakiler de ameliyat olduğu için uzun vadeli karşılaştırma yok.</dd><dt>Riskler</dt><dd>Sinir yaralanması ve akciğer zarına hava kaçması (pnömotoraks) görülebilir.</dd></dl></div>
        <div class="kind"><h3>Damar tipleri</h3><dl><dt>Farklı bir yol</dt><dd>Pıhtı varsa tedavi hastanede başlar; kan sulandırıcı ya da pıhtı eritici tedaviye ve gerekirse ameliyata hekimler karar verir.</dd></dl></div>
      </div>
      <div class="callout"><p>Günlük yaşamda ağır çantayı omzunuzda taşımaktan, kolları baş üstünde uzun süre çalıştırmaktan ve belirtilerinizi artıran tekrarlı hareketlerden kaçınabilirsiniz.</p></div>
    </div>
  </section>

  <section id="egzersizler">
    <div class="wrap">
      <p class="eyebrow">Evde egzersiz</p>
      <h2>Sinir tipi için beş egzersiz</h2>
      <p class="soft">Bu hareketler ve süreleri Amerikan Ortopedi Cerrahları Akademisi (AAOS) ile Kaiser Permanente'nin hasta broşürlerinden alındı; süreler uzman önerisidir, araştırmayla kesinleşmiş değildir. Önce tanının konmuş ve damar tipinin dışlanmış olması gerekir. Ağrı ya da uyuşma artarsa hareketi bırakın ve fizyoterapistinize danışın.</p>
      {ex_grid(["tos_corner", "tos_side", "tos_shrug", "tos_chin", "tos_scap"])}
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(TOS_FAQ)}
    </div>
  </section>

  <section id="uyari">
    <div class="wrap">
      <h2>Ne zaman hemen başvurmalı?</h2>
      <p class="soft"><strong>Hemen 112'yi arayın ya da acil servise gidin:</strong></p>
      <ul class="dots redflags">
        <li>Kolda birden başlayan şişme ve renk değişikliği (mavi, gri ya da mor)</li>
        <li>Elde ya da kolda ani, şiddetli ağrı; soğuk, soluk ya da rengi değişen el veya parmaklar; parmak uçlarında kararma ya da yara</li>
        <li>Nefes darlığı ya da göğüs ağrısı (kol ağrısına eşlik ediyorsa kalp krizi, kolda şişlikle birlikteyse akciğere pıhtı atması olabilir; 112)</li>
        <li>Yüzde kayma, konuşma bozukluğu ya da bir kolda aniden başlayan güçsüzlük (112)</li>
      </ul>
      <p class="soft"><strong>Beklemeden bir hekime başvurun:</strong></p>
      <ul class="dots redflags">
        <li>Elde ya da kolda güçsüzlük veya kasların gözle görülür biçimde incelmesi</li>
        <li>Geçmeyen ya da giderek artan uyuşma, karıncalanma veya ağrı</li>
        <li>Ellerde beceriksizlik, yürürken dengesizlik ya da idrar kontrolünde değişiklik: boyundaki omuriliğin etkilendiğini gösterebilir, aynı gün değerlendirilmelidir</li>
      </ul>
      {CTA_CARD("Boyun, omuz ve kol ağrınız", "torasik çıkış sendromu")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(TOS_SRC)}
    </div>
  </section>
</main>'''

page("torasik-cikis-sendromu.html", "Torasik Çıkış Sendromu",
     "Torasik çıkış sendromu nedir, boyun fıtığı ve karpal tünelden nasıl ayrılır? Sinir ve damar tipleri, tanı, tedavi, evde beş egzersiz ve acil belirtiler.",
     "torasik-cikis-sendromu.html", NECK_CSS, TOS_BODY, "",
     seo_title="Torasik Çıkış Sendromu: Belirtiler, Tanı ve Egzersizler | İhsan Eren",
     condition="Torasik çıkış sendromu", faq_items=TOS_FAQ)
