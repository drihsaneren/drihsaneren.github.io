# -*- coding: utf-8 -*-
# DİRSEK BURSİTİ (olekranon bursiti) (Hastalık rehberi; bölge: omuz/kol; 15 Aralık 2026). Kullanıcı seçimi.
# Egzersiz dozları Kaiser ve Pure Physiotherapy'den (broşür/uzman görüşü). İlaç adı/dozu yazılmadı.

_ex2("ob_bend", "ge_elbow", "Dirseği nazikçe bükme ve açma", "Kolunuzu rahat bırakın. Dirseğinizi ağrısız aralıkta yavaşça bükün, sonra yavaşça açın. Dirseğinizin ucunu masaya ya da koltuk koluna yaslamayın.", "10 tekrar, gün içinde birkaç kez")
_ex2("ob_rot", "ge_rot", "Ön kolu çevirme", "Dirseğiniz yanınızda ve 90 derece bükülü olsun, elinizde bir kalem tutun. Avucunuzu yavaşça yukarı çevirip bekleyin, sonra aşağı çevirip bekleyin.", "Her yönde 15–30 saniye, 2–4 tekrar")
_ex2("ob_flex", "wflex", "Bilek germe", "Kolunuzu avucunuz aşağı bakacak biçimde öne uzatın. Diğer elinizle parmaklarınızı yukarı ve kendinize doğru nazikçe çekin; ön kolunuzda hafif bir gerilme hissedin.", "15–30 saniye, 2–4 tekrar")
_ex2("ob_grip", "grip", "Top sıkma", "Yumuşak bir topu avucunuzda sıkın ve bırakın. Ağrı belirgin artarsa daha hafif sıkın.", "5 saniye tutun, en çok 15 tekrar, günde en az 1 kez")

OB_FAQ = [
    ("Dirseğimdeki şişlik kendiliğinden geçer mi?", "Mikroplu olmayan bursitlerin çoğu dirseği korumayla haftalar içinde yatışır. 2016'da yayımlanan bir çalışmada, bandaj ya da sıvı alma gibi yöntemlerle tedavi edilen 83 kişinin %65–85'i 4 haftada düzeldi; şikâyeti uzun süredir devam edenlerde düzelme daha zordu. Bazı kişilerde ağrısız bir şişlik aylarca, hatta bir iki yıl kalabilir."),
    ("Mikroplu bursiti nasıl anlarım?", "Kesin ayrımı evde yapamazsınız. Artan kızarıklık, sıcaklık, belirgin hassasiyet, ateş, titreme ve ciltte kesik ya da akıntı enfeksiyonu düşündürür. Ateşin olmaması enfeksiyonu dışlamaz. Bu belirtilerden biri varsa aynı gün hekime başvurun; gerekirse keseden sıvı alınarak incelenir."),
    ("Şişliği iğneyle boşalttırmalı mıyım?", "Rutin olarak gerekmez. Enfeksiyon kuşkusunda tanı için ya da belirgin rahatsızlık varsa hekiminiz sıvıyı alabilir. Şişliği kendiniz delmeyin; enfeksiyona yol açabilirsiniz."),
    ("Kortizon iğnesi işe yarar mı?", "Araştırmalar çelişkili. 2014'teki bir derleme sonucu iyileştirmediğini ve deride incelme gibi riskleri olduğunu, 2023'teki bir derleme ise belirtilerin süresini kısalttığını bildirdi; ikisi de komplikasyonların arttığı konusunda birleşiyor. Enfeksiyon varsa yapılmaz. Karar hekiminizindir."),
    ("Dirseğimi tamamen hareketsiz mi tutmalıyım?", "Hayır. Altta yatan eklem genellikle sağlamdır. Dirseğinizin ucuna yaslanmaktan kaçınarak eklemi nazikçe hareket ettirmek sertliği önlemeye yardım eder."),
]

OB_SRC = [
    "StatPearls. " + ext("https://www.ncbi.nlm.nih.gov/books/NBK470291/", "Olecranon bursitis") + ". Güncelleme: 13 Aralık 2025.",
    "NHS. " + ext("https://www.nhs.uk/conditions/bursitis/", "Bursitis") + ". 30 Ekim 2023.",
    "American Academy of Orthopaedic Surgeons (OrthoInfo). " + ext("https://www.orthoinfo.org/bodypart/elbow/elbow-olecranon-bursitis", "Elbow (olecranon) bursitis") + ".",
    "Cleveland Clinic. " + ext("https://my.clevelandclinic.org/health/diseases/22553-elbow-olecranon-bursitis", "Elbow (olecranon) bursitis") + ". 16 Mart 2022.",
    "Aneurin Bevan University Health Board. " + ext("https://abuhb.nhs.wales/files/patient-information-leaflets1/accidents-and-minor-injuries/bursitis-advice-piu1733-1-pdf/", "Bursitis advice") + ". Şubat 2025.",
    "Northern Care Alliance NHS Foundation Trust. " + ext("https://www.northerncarealliance.nhs.uk/patient-information/patient-leaflets/emergency-and-urgent-care-bursitis", "Bursitis") + ". Ekim 2025.",
    "NHS Lothian. " + ext("https://policyonline.nhslothian.scot/wp-content/uploads/2024/12/Olecranon-Bursitis.pdf", "Olecranon bursitis") + ". Şubat 2024.",
    "Sayegh ET, Strauch RJ. " + ext("https://www.springermedizin.de/treatment-of-olecranon-bursitis-a-systematic-review/8412424", "Treatment of olecranon bursitis: a systematic review") + ". Arch Orthop Trauma Surg. 2014.",
    "Kaur IP, Mughal MS, Aslam F, Schram J, Bansal P. " + ext("https://www.reumatologiaclinica.org/en-non-surgical-treatment-aseptic-olecranon-bursitis-articulo-S217357432300103X", "Non-surgical treatment of aseptic olecranon bursitis: a systematic review") + ". Reumatol Clin. 2023;19:482–487.",
    ext("https://www.qxmd.com/r/26463567", "A randomized trial among compression plus nonsteroidal antiinflammatory drugs, aspiration, and aspiration with steroid injection for nonseptic olecranon bursitis") + ". Clin Orthop Relat Res. 2016.",
    "Blackwell JR, Hay BA, Bolt AM, Hay SM. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC4935058", "Olecranon bursitis: a systematic overview") + ". Shoulder Elbow. 2014;6(3):182–190.",
    "Kaiser Permanente. " + ext("https://healthy.kaiserpermanente.org/health-wellness/health-encyclopedia/he.elbow-bursitis-exercises.av2579", "Elbow bursitis: exercises") + ". 24 Temmuz 2026.",
    "Pure Physiotherapy. " + ext("https://purephysiotherapy.co.uk/exercise-plans/early-olecranon-bursitis-exercise-programme", "Early olecranon bursitis exercise programme") + ". 11 Temmuz 2025.",
]

OB_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Hastalık rehberi</p>
    <h1>Dirsek bursiti</h1>
    <p class="lede">Dirseğinizin ucunda küçük bir yumurtayı andıran, yumuşak bir şişlik mi belirdi? Dirsek ucundaki kemikle deri arasında, sürtünmeyi azaltan ince bir kese (bursa) vardır. Uzun süre yaslanınca ya da bir darbeden sonra içi sıvı dolup şişebilir. Çoğu haftalar içinde yatışır; önemli olan mikroplu olanı zamanında fark etmektir. Bu rehber farkı, evde bakımı ve dört nazik hareketi anlatıyor.</p>
    <p class="meta">Son güncelleme: 15 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>3'te 2</b><span>Mikroplu olmayan dirsek bursitlerinin yaklaşık oranı</span></div>
        <div class="stat"><b>1–2 hafta</b><span>Evde bakıma karşın düzelmiyorsa ya da artıyorsa hekime başvurun</span></div>
        <div class="stat"><b>Yaslanmayın</b><span>En sık neden, dirsek ucuna tekrarlanan bası ve küçük darbeler</span></div>
        <div class="stat"><b>Aynı gün</b><span>Artan kızarıklık, sıcaklık ya da ateş varsa hekime başvurun</span></div>
      </div>
    </div>
  </section>

  <section id="nedir">
    <div class="wrap two">
      <div>
        <h2>Nedir, ne hissedilir?</h2>
        <p class="soft">Tıptaki adı olekranon bursitidir. Çoğu zaman ilk belirti şişliktir. Şişlik ağrısız olabilir; ağrı varsa dirseğin ucuna basınca ya da dirseği bükünce artar. Dirseğin hareketi genellikle korunur.</p>
      </div>
      <div>
        <h2>Neden olur?</h2>
        <ul class="dots">
          <li>Masaya, koltuk koluna ya da sert zemine uzun süre yaslanmak</li>
          <li>Dirsek ucuna sert bir darbe ya da düşme</li>
          <li>Deriden giren bakteriler; çoğunlukla bir kesik, sıyrık ya da yaralanma sonrasında</li>
          <li>Gut ve romatoid artrit gibi hastalıklar</li>
        </ul>
      </div>
    </div>
  </section>

  <section id="fark">
    <div class="wrap">
      <h2>Mikroplu mu, değil mi?</h2>
      <div class="kinds">
        <div class="kind"><h3>Mikroplu olmayan (aseptik)</h3><dl><dt>Daha olası bulgular</dt><dd>Ağrısız ya da hafif ağrılı, yumuşak şişlik. Hafif kızarıklık ve sıcaklık bunda da olabilir.</dd></dl></div>
        <div class="kind"><h3>Mikroplu (septik)</h3><dl><dt>Daha olası bulgular</dt><dd>Belirgin hassasiyet, artan ya da yayılan kızarıklık, sıcaklık, yakında bir kesik ya da sıyrık, ateş veya titreme.</dd></dl></div>
      </div>
      <div class="callout"><p>Ateşin olmaması enfeksiyonu dışlamaz; mikroplu bursitte ateş her zaman görülmez. Hekimler bile yalnızca muayeneyle her zaman ayırt edemeyebilir. Kuşkuda kalırsanız aynı gün hekime başvurun.</p></div>
    </div>
  </section>

  <section id="evde">
    <div class="wrap">
      <h2>Evde neler yapabilirsiniz?</h2>
      <p class="soft">Enfeksiyon belirtisi yoksa:</p>
      <ul class="tx">
        <li><b>Yaslanmayın</b><span>Dirseğinizin ucunu masaya, koltuk koluna ve araç kapısına yaslamaktan kaçının; gerekirse yumuşak bir dirseklik kullanabilirsiniz.</span></li>
        <li><b>Soğuk uygulayın</b><span>İnce bir havluya sarılı buz paketini yaklaşık 10 dakika, gün içinde birkaç saatte bir uygulayabilirsiniz; 20 dakikayı geçmeyin.</span></li>
        <li><b>Nazikçe hareket edin</b><span>Dirseğinizi ağrısız aralıkta bükmeyi sürdürün; amaç eklemin sertleşmesini önlemektir.</span></li>
        <li><b>Cildi koruyun</b><span>Dirsekteki kesik ve sıyrıkları temizleyip kapatın; şişliği delmeyin.</span></li>
        <li><b>Ağrı kesici</b><span>Kullanmanız gerekiyorsa hangisinin size uygun olduğunu hekiminize sorun.</span></li>
      </ul>
    </div>
  </section>

  <section id="tedavi">
    <div class="wrap">
      <p class="eyebrow">Tedavi</p>
      <h2>Hekim neler önerebilir?</h2>
      <div class="kinds">
        <div class="kind"><h3>Sıvı almak</h3><dl><dt>Ne zaman?</dt><dd>Enfeksiyonu araştırmak ya da belirgin rahatsızlığı azaltmak için; herkese rutin olarak yapılmaz.</dd></dl></div>
        <div class="kind"><h3>Kortizon iğnesi</h3><dl><dt>Araştırmalar</dt><dd>Belirtileri kısaltabilir, ama deride incelme gibi riskleri vardır; bu yüzden ilk seçenek değildir ve enfeksiyonda yapılmaz.</dd></dl></div>
        <div class="kind"><h3>Enfeksiyonda</h3><dl><dt>Antibiyotik</dt><dd>Hangi ilacın, ne kadar süre kullanılacağına hekim karar verir.</dd></dl></div>
        <div class="kind"><h3>Ameliyat</h3><dl><dt>Son seçenek</dt><dd>2014 derlemesinde ameliyatsız tedavi ameliyata göre daha etkili ve güvenli bulundu. Ameliyat, diğer yöntemlerle düzelmeyen olgularda düşünülür.</dd></dl></div>
      </div>
      <p class="soft" style="margin-top:14px">Bu alandaki çalışmaların çoğu küçük ve kanıt düzeyi düşüktür.</p>
    </div>
  </section>

  <section id="egzersizler">
    <div class="wrap">
      <p class="eyebrow">Evde egzersiz</p>
      <h2>Sertliği önlemek için dört nazik hareket</h2>
      <p class="soft">Egzersiz bursiti “geçirmez”; amaç dirseğin hareketini korumaktır. Süreler hasta broşürlerinden alındı, ilk hareketin tekrar sayısı genel öneridir. Enfeksiyon kuşkusu varsa egzersiz yapmadan önce hekiminize başvurun. Ağrı artarsa hareketi küçültün ya da bırakın.</p>
      {ex_grid(["ob_bend", "ob_rot", "ob_flex", "ob_grip"])}
    </div>
  </section>

  <section id="korunma">
    <div class="wrap">
      <h2>Yeniden şişmemesi için</h2>
      <ul class="dots">
        <li>Uzun süre yaslanmanız gereken işlerde dirseğinizin altına yumuşak bir ped koyun.</li>
        <li>Basınç yapan işlerde düzenli mola verin.</li>
        <li>Masada ön kolunuzu destekleyin, dirseğinizin ucuna yüklenmeyin; <a href="masa-basi.html">masa başı</a> rehberinde çalışma düzeni için öneriler bulabilirsiniz.</li>
      </ul>
      <p class="soft">Dirseğin dış yanındaki ağrı için <a href="tenisci-dirsegi.html">tenisçi dirseği</a>, iç yanındaki ağrı için <a href="golfcu-dirsegi.html">golfçü dirseği</a>, serçe parmakta uyuşma için <a href="kubital-tunel-sendromu.html">kübital tünel</a> rehberine bakabilirsiniz.</p>
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(OB_FAQ)}
    </div>
  </section>

  <section id="uyari">
    <div class="wrap">
      <h2>Ne zaman başvurmalı?</h2>
      <p class="soft"><strong>Aynı gün hekime, gerekirse acil servise başvurun:</strong></p>
      <ul class="dots redflags">
        <li>Dirsekte artan ya da kola yayılan kızarıklık ve sıcaklık</li>
        <li>Ateş, titreme ya da kendinizi hasta hissetmek</li>
        <li>Şişlikten sıvı ya da irin akması</li>
        <li>Düşme ya da darbeden sonra şiddetli ağrı, şekil bozukluğu ya da dirseği hareket ettirememek</li>
        <li>Çok şiddetli, keskin ağrı</li>
        <li>Diyabetiniz varsa ya da bağışıklığınızı baskılayan bir tedavi görüyorsanız, dirsekte yeni başlayan kızarık ve ağrılı şişlik</li>
      </ul>
      <p class="soft">Evde bakıma karşın şişlik 1–2 haftada azalmıyor ya da artıyorsa hekiminize başvurun.</p>
      {CTA_CARD("Dirsek ağrınız", "dirsek bursiti")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(OB_SRC)}
    </div>
  </section>
</main>'''

page("dirsek-bursiti.html", "Dirsek Bursiti",
     "Dirsek ucunda şişlik (olekranon bursiti): neden olur, mikroplu olan nasıl fark edilir, evde bakım, tedavi, dört nazik hareket ve ne zaman hekime başvurmalı?",
     "dirsek-bursiti.html", NECK_CSS, OB_BODY, "",
     seo_title="Dirsek Bursiti: Dirsek Ucunda Şişlik ve Evde Bakım | İhsan Eren",
     condition="Olekranon bursiti", faq_items=OB_FAQ)
