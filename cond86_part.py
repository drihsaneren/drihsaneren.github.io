# -*- coding: utf-8 -*-
# BÖBREK HASTALIĞINDA EGZERSİZ (Rehabilitasyon rehberi; 26 Aralık 2026). Yeni çizim yok; genel güç egzersizleri, hastalığa özel doz bilinmiyor.
_ex2("bh_walk", "walk", "Yürüyüş", "Düz zeminde, konuşabildiğiniz ama şarkı söyleyemediğiniz tempoda yürüyün. Yavaş başlayın, sonunda yavaşlayın. Uzun yürüyemiyorsanız günü kısa parçalara bölün.", "5–10 dakikayla başlayın, haftadan haftaya artırın")
_ex2("bh_sts", "sts", "Sandalyeden kalkıp oturma", "Sağlam bir sandalyenin önüne oturun. Nefes verirken ayağa kalkın, yavaşça oturun. Gerekirse ellerinizden destek alın.", "8–10 tekrar, 1–2 set")
_ex2("bh_kext", "mn_kext", "Oturarak diz açma", "Sandalyede dik oturun. Bir dizinizi yavaşça düzleştirin, kısa süre bekleyin ve kontrollü indirin. Nefesinizi tutmayın.", "Her bacakta 8–10 tekrar, 1–2 set")
_ex2("bh_heel", "heel2", "Topuk yükseltme", "Tezgâha tutunun. Topuklarınızı kaldırıp parmak uçlarınızda yükselin, yavaşça inin.", "8–10 tekrar, 1–2 set")

BH_FAQ = [
    ("Egzersiz böbreklerime zarar verir mi?", "İncelediğimiz kılavuz, engelleyen bir durum yoksa ve eşlik eden hastalıklar kontrol altındaysa hareketi öneriyor. Yararı en çok tansiyon, bedensel güç ve yaşam kalitesinde gösterildi. Egzersizin böbrek hastalığını iyileştirdiği ya da diyalizi önlediği söylenemez."),
    ("Diyaliz günü egzersiz yapabilir miyim?", "Pek çok merkezde diyaliz sırasında, gözetim altında yatakta bisiklet çevrilir. Kılavuz, seansın ilk 30 dakikasında başlanmamasını öneriyor. Merkezinizde böyle bir program olup olmadığını sorun. Diyaliz çıkışında hâlsizlik ve baş dönmesi olabilir; o saatlerde egzersiz yapmayın, belirgin ya da yineliyorsa ekibinize söyleyin."),
    ("Fistül kolumla ağırlık kaldırabilir miyim?", "Kılavuz, hafif üst gövde güç egzersizinin damar erişimine zarar verdiğini gösteren bir kanıt olmadığını yazıyor. Fistülünüz yeni açıldıysa ya da kateteriniz varsa ne zaman ve ne kadar yüklenebileceğinizi diyaliz ekibinize sorun. O kolu sıkan bant ya da kemer kullanmayın."),
    ("Böbrek nakli oldum. Neler değişir?", "Engel yoksa düzenli hareket önerilir: haftada toplam 150 dakika ve en az 3 gün planlı egzersiz, dayanıklılık ve güç birlikte. Nakledilen böbreğe darbe gelebilecek temas sporları ve aşırı uzun süreli zorlanma için nakil ekibinizle konuşun."),
    ("Egzersizden sonra ne kadar su içmeliyim?", "Bu kişiye göre değişir. Diyalizde ya da ileri evredeyseniz sıvınız kısıtlanmış olabilir; terlediğiniz için kendiliğinizden daha çok içmeyin, size verilen miktarı aşmadan ne yapabileceğinizi ekibinize sorun. Spor içecekleri potasyum ve tuz içerebilir."),
]

BH_SRC = [
    "Baker LA, March DS, Wilkinson TJ, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC8862368", "Clinical practice guideline exercise and lifestyle in chronic kidney disease") + ". BMC Nephrol. 2022;23:75.",
    "Bernier-Jean A, Beruni NA, Bondonno NP, et al. " + ext("https://ro.ecu.edu.au/ecuworks2022-2026/122", "Exercise training for adults undergoing maintenance dialysis") + ". Cochrane Database Syst Rev. 2022;(1):CD014653.",
    "NHS. " + ext("https://www.nhs.uk/live-well/exercise/physical-activity-guidelines-older-adults/", "Physical activity guidelines for older adults") + ". 15 Ağustos 2024.",
]

BH_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Rehabilitasyon rehberi</p>
    <h1>Böbrek hastalığında egzersiz</h1>
    <p class="lede">Süregen böbrek hastalığı ve diyaliz, gücünüzü ve enerjinizi azaltabilir; yorgunluk da hareketi azaltır. Bu döngü küçük adımlarla kırılabilir. Hekiminiz uygun görüyorsa diyalizde olsanız bile hareket edebilirsiniz.</p>
    <p class="meta">Son güncelleme: 26 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>150 dakika</b><span>Haftalık hedef: orta tempoda toplam süre. Azı da hiç hareket etmemekten iyidir</span></div>
        <div class="stat"><b>%44</b><span>Uluslararası bir araştırmada hiç egzersiz yapmadığını söyleyen hemodiyaliz hastaları</span></div>
        <div class="stat"><b>+50 m</b><span>Diyaliz hastalarında 2–6 aylık egzersizle 6 dakikada yürünen yolda ortalama artış</span></div>
        <div class="stat"><b>2 gün</b><span>Haftada en az bu kadar güç, denge ve esneklik çalışması</span></div>
      </div>
    </div>
  </section>

  <section id="arastirma">
    <div class="wrap two">
      <div>
        <h2>Araştırmalar ne gösteriyor?</h2>
        <p class="soft">2022 tarihli Cochrane derlemesi diyaliz hastalarında 89 çalışmayı (4.291 kişi) inceledi.</p>
        <ul class="dots">
          <li><strong>Yürüme:</strong> 6 dakikada yaklaşık 50 metre daha fazla (orta düzeyde kanıt)</li>
          <li><strong>Bacak gücü:</strong> 30 saniyede yaklaşık 2 kez daha fazla kalkıp oturma (orta düzeyde kanıt)</li>
          <li><strong>Çökkünlük belirtileri:</strong> muhtemelen azalıyor (orta düzeyde kanıt)</li>
          <li><strong>Yorgunluk ve bedensel yaşam kalitesi:</strong> iyileşebilir (düşük kanıt)</li>
        </ul>
        <p class="soft">Yaşam süresine ve kalp hastalığına etkisi bilinmiyor. Çalışmaların azında yan etkiler kaydedildiği için güvenlik konusunda da kesin konuşulamıyor.</p>
      </div>
      <div>
        <h2>Durumunuza göre</h2>
        <ul class="dots">
          <li><strong>Diyalize girmiyorsanız:</strong> her gün hareket, haftada toplam 150 dakika; oturmayı sık sık bölün</li>
          <li><strong>Hemodiyalizdeyseniz:</strong> aynı hedef geçerli; diyaliz sırasında ya da öbür günlerde. Programın gözetim altında yapılması önerilir</li>
          <li><strong>Diyalize yeni başladıysanız:</strong> kılavuz, diyaliz sırasında yapılan egzersize ilk 3 ayda başlanmamasını öneriyor; öbür günlerde ne yapabileceğinizi ekibinize sorun</li>
          <li><strong>Nakil olduysanız:</strong> dayanıklılık ve güç birlikte, haftada en az 3 gün</li>
        </ul>
      </div>
    </div>
  </section>

  <section id="tempo">
    <div class="wrap">
      <h2>Ne kadar zorlanmalı?</h2>
      <p class="soft">Tansiyon ilaçları nabzı değiştirebildiği için nabza değil nefesinize bakın: konuşabiliyor ama şarkı söyleyemiyorsanız tempo uygundur. <a href="konusma-testi.html">Konuşma testi</a> sayfasında deneyebilirsiniz. Arada dinlenerek 5 dakikalık parçalarla başlayın ve haftadan haftaya azar azar artırın.</p>
      <div class="callout"><p>Başlamadan ve planınızı belirgin değiştirmeden önce ekibinizle konuşun: tansiyonunuz, kansızlığınız, potasyumunuz, kalp durumunuz ve şeker ilaçlarınız egzersiz planını etkiler.</p></div>
    </div>
  </section>

  <section id="egzersizler">
    <div class="wrap">
      <p class="eyebrow">Evde egzersiz</p>
      <h2>Bacak gücü ve dayanıklılık için dört egzersiz</h2>
      <p class="soft">Bunlar genel güç ve dayanıklılık egzersizleridir; böbrek hastalığında en iyi egzersiz programı henüz bilinmiyor. Başlamadan önce nefroloji hekiminizin onayını alın. Nefesinizi tutmayın ve kendinizi iyi hissetmediğiniz gün ara verin.</p>
      {ex_grid(["bh_walk", "bh_sts", "bh_kext", "bh_heel"], "ex four")}
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(BH_FAQ)}
    </div>
  </section>

  <section id="uyari">
    <div class="wrap">
      <h2>Ne zaman durmalı, ne zaman ertelemeli?</h2>
      <p class="soft"><strong>Durun ve beklemeden 112'yi arayın:</strong></p>
      <ul class="dots redflags">
        <li>Göğüste ağrı ya da baskı; dinlenince geçmeyen nefes darlığı</li>
        <li>Bayılma ya da çok düzensiz kalp atışı</li>
        <li>Yüzde kayma, kolda güçsüzlük ya da konuşma bozukluğu</li>
        <li>Kaslarda hızla artan belirgin güçsüzlük, özellikle diyaliz seansı kaçırdıysanız (potasyum yükselmiş olabilir)</li>
        <li>Fistül ya da kateter yerinden durmayan kanama (kuvvetle bastırın)</li>
      </ul>
      <p class="soft"><strong>Bugün egzersiz yapmayın ve ekibinize danışın:</strong></p>
      <ul class="dots redflags">
        <li>Ateşiniz ya da enfeksiyonunuz varsa</li>
        <li>Tansiyonunuz yakınma yapacak kadar yüksek ya da düşükse, başınız dönüyorsa</li>
        <li>Yakın zamanda kalp krizi geçirdiyseniz ya da nedeni bulunmamış göğüs ağrınız varsa</li>
        <li>Ayaklarınızda şişlik ya da nefes darlığı her zamankinden fazlaysa</li>
      </ul>
      <p class="soft"><strong>Fistülünüzde her zamanki titreşimi hissetmiyorsanız</strong> beklemeden diyaliz merkezinizi arayın; ulaşamazsanız acil servise gidin.</p>
      <p class="soft"><strong>Şeker düşürücü ilaç kullanıyorsanız:</strong> titreme ya da soğuk terleme olursa durun ve şekerinizi ölçün.</p>
      {CTA_CARD("Nefroloji hekiminizin onayıyla güç, denge ve dayanıklılık çalışması", "böbrek hastalığında (hekim onaylı) egzersiz programı")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(BH_SRC)}
    </div>
  </section>
</main>'''

page("bobrek-hastaligi-egzersiz.html", "Böbrek Hastalığında Egzersiz",
     "Süregen böbrek hastalığında, diyalizde ve nakilden sonra egzersiz: ne kadar, ne zaman, fistül ve sıvı kısıtlaması, araştırmalar, dört egzersiz ve durma işaretleri.",
     "bobrek-hastaligi-egzersiz.html", NECK_CSS, BH_BODY, "",
     seo_title="Böbrek Hastalığında ve Diyalizde Egzersiz | İhsan Eren",
     condition="Kronik böbrek hastalığı", faq_items=BH_FAQ)
