# -*- coding: utf-8 -*-
# BOYUNDA OMURİLİK BASISI (dejeneratif servikal miyelopati; Hastalık rehberi, bölge: boyun; 26 Aralık 2026).
# Bilerek ev egzersizi bölümü yok: BMJ 2018, ameliyat öncesi fizyoterapinin yalnız uzman birimlerce önerilmesini istiyor.

BO_FAQ = [
    ("Boyun fıtığından farkı ne?", "Boyun fıtığı çoğu zaman omurilikten çıkan tek bir sinir kökünü sıkıştırır; ağrı ve uyuşma genellikle bir kola yayılır. Omurilik basısında ise etkilenen, omuriliğin kendisidir: iki elde beceriksizlik, yürürken dengesizlik ve bacaklarda sertlik görülebilir. Fıtık, omurilik basısının nedenlerinden biri de olabilir."),
    ("MR'ımda omurilikte bası yazıyor ama hiç yakınmam yok. Ne yapmalıyım?", "Bu sık görülen bir bulgudur: 40–80 yaş arası 183 gönüllünün 108'inde (%59) MR'da bası vardı, yalnızca ikisi yakınma bildirdi. Yakınmasız 199 kişinin izlendiği bir çalışmada ise bir yılda %8'inde, izlem boyunca toplam %22'sinde hastalık gelişti. Koruyucu amaçla ameliyat önerilmiyor; hangi belirtilerde başvuracağınızı hekiminizle konuşun."),
    ("Fizik tedavi basıyı geçirir mi?", "Hayır; egzersiz omurilik üzerindeki basıyı kaldırmaz. Ameliyat olmamış 167 kişiyle yapılan bir ankette, fizyoterapi alan 82 kişinin 16'sı (%19,5) yarar gördüğünü söyledi; hafif ve orta düzeyde bu oran yaklaşık %29, ağır düzeyde %6 idi. Rehabilitasyonun yeri ve içeriği, sizi izleyen omurga ekibiyle birlikte belirlenir."),
    ("Boynuma manipülasyon yaptırabilir miyim?", "Hayır. Omurilik basısı olan ya da bundan şüphelenilen kişilerde boyun manipülasyonu (boynu “kütletme”) yapılmamalıdır; omurilikteki hasarı artırabilir. Boyun çekme (traksiyon) için de benzer riskler bildirilmiştir. Sizi tedavi eden herkese bu tanıyı söyleyin."),
    ("Ameliyat her şeyi eski hâline getirir mi?", "Ameliyatın ilk amacı kötüleşmeyi durdurmaktır. Bir Londra hastanesinin hasta broşürüne göre uzun dönemde yaklaşık yarısı bir miktar iyileşme bildirir, %40'ı aynı kalır, en çok %10'u kötüleşir. İyileşmenin büyük bölümü ilk aylarda olur; 12 aydan sonra ek iyileşme olasılığı düşüktür."),
]

BO_SRC = [
    "Davies BM, Mowforth OD, Smith EK, Kotter MRN. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC6074604", "Degenerative cervical myelopathy") + ". BMJ. 2018;360:k186.",
    ext("https://www.aafp.org/afp/2020/1215/p740", "Degenerative cervical myelopathy: recognition and management") + ". Am Fam Physician. 2020;102(12):740–750.",
    "Malone A, Sofiany M, Dawood G, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC12059671/", "Duration of symptoms before diagnosis in degenerative cervical myelopathy: a systematic review and meta-analysis") + ". Brain Spine. 2025;5:104252.",
    "Jiang Z, Davies B, Zipser C, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC11289544", "The frequency of symptoms in patients with a diagnosis of degenerative cervical myelopathy: results of a scoping review") + ". Global Spine J. 2024;14(4):1395–1421.",
    "Butler MB, Mowforth OD, Badran A, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC9109573", "Provision and perception of physiotherapy in the nonoperative management of degenerative cervical myelopathy") + ". Global Spine J. 2022;12(4):638–645.",
    "King's College Hospital NHS Foundation Trust. " + ext("https://www.kch.nhs.uk/wp-content/uploads/2023/12/3464-Degenerative-Cervical-Myelopathy-PIL-v10_FINAL.pdf", "Degenerative cervical myelopathy: preparing you for neck surgery and recovery") + ". Aralık 2023.",
]

BO_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Hastalık rehberi</p>
    <h1>Boyunda omurilik basısı (servikal miyelopati)</h1>
    <p class="lede">Elleriniz beceriksizleşti, düğme iliklemek ya da yazı yazmak zorlaştı mı? Yürürken dengeniz bozuluyor mu? Bunlardan biri, özellikle de ikisi bir aradaysa nedeni boyunda omuriliğe binen bası olabilir. Sinsi başlar, başka hastalıklarla karışır ve erken tanınması önemlidir. Bu sayfa belirtileri tanımanıza ve doğru zamanda doğru hekime ulaşmanıza yardım etmek için hazırlandı.</p>
    <p class="meta">Son güncelleme: 26 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>50 yaş üstü</b><span>Tanı çoğunlukla 50 yaşından sonra konur; 40 yaşından önce seyrektir</span></div>
        <div class="stat"><b>15 ay</b><span>Belirtilerin başlamasından tanıya kadar geçen ortalama süre (5 çalışma, 897 kişi); çalışmalar arasında çok değişiyor</span></div>
        <div class="stat"><b>%82</b><span>Tanı almış kişilerde elde uyuşma görülme sıklığı</span></div>
        <div class="stat"><b>%72</b><span>Tanı almış kişilerde yürüme bozukluğu görülme sıklığı</span></div>
      </div>
    </div>
  </section>

  <section id="nedir">
    <div class="wrap two">
      <div>
        <h2>Nedir?</h2>
        <p class="soft">Yaşla birlikte boyun omurlarındaki diskler, eklemler ve bağlar değişir; omuriliğin geçtiği kanal daralabilir. Daralma omuriliği sıkıştırıp işlevini bozarsa buna dejeneratif servikal miyelopati denir. Tıp dilinde “servikal” boyun, “miyelopati” omurilik hastalığı demektir.</p>
        <p class="soft">Gidişi kişiden kişiye çok değişir. Hafif ve orta düzeyde olup ameliyatsız izlenenlerin %20–60'ında üç ile altı yıl içinde kötüleşme bildirilmiştir; kimin kötüleşeceği önceden kestirilemiyor.</p>
      </div>
      <div>
        <h2>Ne hissedilir?</h2>
        <ul class="dots">
          <li>Ellerde uyuşma, karıncalanma ve ince işlerde beceri kaybı</li>
          <li>Yürürken dengesizlik, bacaklarda sertlik ya da güçsüzlük, düşmeler</li>
          <li>Boyunda ağrı ya da tutukluk; hastaların yaklaşık yarısında boyun ağrısı yoktur</li>
          <li>Boynu öne eğince sırttan aşağı inen, elektrik çarpması gibi his</li>
          <li>İdrar ya da dışkı kontrolünde değişiklik</li>
        </ul>
      </div>
    </div>
  </section>

  <section id="karisir">
    <div class="wrap">
      <h2>Neyle karışır?</h2>
      <div class="kinds">
        <div class="kind"><h3>Karpal tünel sendromu</h3><dl><dt>İpucu</dt><dd>42 hastalık bir çalışmada hastaların %43'üne önce karpal tünel tanısı konmuştu. İki elde birden uyuşma varsa ve yürüyüş de bozulduysa boyun da değerlendirilmelidir. <a href="karpal-tunel-sendromu.html">Karpal tünel</a> rehberi.</dd></dl></div>
        <div class="kind"><h3>Boyun fıtığı (sinir kökü basısı)</h3><dl><dt>İpucu</dt><dd>Çoğu zaman tek kola yayılan ağrı. Muayenede refleksler sinir kökü basısında azalır, omurilik basısında artar. <a href="boyun-fitigi.html">Boyun fıtığı</a> rehberi.</dd></dl></div>
        <div class="kind"><h3>Bel kanalı darlığı</h3><dl><dt>İpucu</dt><dd>Yürürken bacaklarda ağrı ve ağırlık, oturunca rahatlama; ellerde yakınma beklenmez. <a href="dar-kanal.html">Dar kanal</a> rehberi.</dd></dl></div>
        <div class="kind"><h3>Başka sinir sistemi hastalıkları</h3><dl><dt>İpucu</dt><dd>Multipl skleroz, B12 vitamini eksikliği ve motor nöron hastalığı benzer yakınmalar yapabilir. Ayrımı hekim muayene ve tetkiklerle yapar.</dd></dl></div>
      </div>
    </div>
  </section>

  <section id="tani">
    <div class="wrap">
      <h2>Tanı nasıl konur?</h2>
      <p class="soft">Hekiminiz ellerinizin gücüne ve becerisine, reflekslerinize, his duyunuza ve yürüyüşünüze bakar. Şüphe varsa boyun MR'ı istenir; tanı için temel tetkik budur. MR'daki basının derecesi yakınmaların ağırlığıyla her zaman uyuşmaz; bu yüzden görüntü muayeneyle birlikte değerlendirilir.</p>
      <p class="soft">Başvuracağınız bölüm nöroloji ya da beyin ve sinir cerrahisi olabilir; fizik tedavi ve rehabilitasyon hekiminiz de sizi yönlendirebilir. Acil başvuru gerektiren durumlar sayfanın sonundadır.</p>
    </div>
  </section>

  <section id="tedavi">
    <div class="wrap">
      <p class="eyebrow">Tedavi</p>
      <h2>Karar neye göre verilir?</h2>
      <div class="kinds">
        <div class="kind"><h3>Orta ve ağır düzey</h3><dl><dt>Öneri</dt><dd>Uluslararası kılavuz, omurilik üzerindeki basıyı kaldıran ameliyatı öneriyor. Belirtiler ilerliyorsa da aynı öneri geçerli.</dd></dl></div>
        <div class="kind"><h3>Hafif ve değişmeyen</h3><dl><dt>Öneri</dt><dd>Yakınmalara yönelik tedavi ve düzenli kontrol. Kötüleşme olursa cerrahi yeniden değerlendirilir.</dd></dl></div>
        <div class="kind"><h3>Yakınma yok, yalnız MR'da bası</h3><dl><dt>Öneri</dt><dd>Koruyucu ameliyat önerilmiyor. Hangi belirtilere dikkat edeceğinizi öğrenin; biri ortaya çıkarsa beklemeden başvurun.</dd></dl></div>
        <div class="kind"><h3>Zamanlama</h3><dl><dt>Neden önemli?</dt><dd>Yaklaşık 750 hastalık bir araştırma dizisi, belirtilerin başlamasından sonraki altı ay içinde tedavi edilenlerin en iyi iyileşme şansına sahip olduğunu düşündürüyor.</dd></dl></div>
      </div>
    </div>
  </section>

  <section id="gunluk">
    <div class="wrap two">
      <div>
        <h2>Tanı konduysa günlük hayatta</h2>
        <ul class="dots">
          <li>Boynunuza manipülasyon ya da elle sert uygulama yaptırmayın</li>
          <li>Boyna büyük yük ya da darbe bindiren işlerden kaçının: üst gövdeyle ağırlık çalışması, darbeli sporlar</li>
          <li>Düşme riskini azaltın: iyi aydınlatma, kaymayan ayakkabı, toplanmış kablolar. <a href="ev-guvenligi.html">Ev güvenliği listesi</a> yardımcı olabilir</li>
          <li>El becerinizi ve yürüyüşünüzü izleyin; değişiklik olursa kontrol tarihini beklemeden haber verin</li>
        </ul>
      </div>
      <div>
        <h2>Ameliyattan sonra</h2>
        <p class="soft">Aşağıdakiler Londra'daki King's College Hastanesi'nin broşüründen; kendi cerrahınızın söyledikleri önceliklidir.</p>
        <ul class="dots">
          <li>Kısa yürüyüşlerle başlayıp yavaş yavaş artırma</li>
          <li>Eve döndükten sonraki ilk haftadan itibaren her gün denge, bacak gücü ve el becerisi egzersizleri</li>
          <li>Hafif işe 2–4, ağır bedensel işe 6–12 hafta sonra dönüş</li>
          <li>Ağırlık çalışması, darbeli egzersiz ve yüzmeye 6 hafta ara</li>
        </ul>
      </div>
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(BO_FAQ)}
    </div>
  </section>

  <section id="uyari">
    <div class="wrap">
      <h2>Ne zaman hekime başvurmalı?</h2>
      <p class="soft"><strong>Hemen acil servise gidin:</strong></p>
      <ul class="dots redflags">
        <li>Yürümeniz ya da el beceriniz günler içinde hızla kötüleşiyorsa</li>
        <li>İdrarınızı ya da dışkınızı tutamıyor, idrar yapamıyorsanız ya da cinsel işlevde yeni bir kayıp varsa</li>
        <li>Makat ve cinsel organ çevresinde uyuşma başladıysa</li>
        <li>Düşme ya da kazadan sonra kollarda veya bacaklarda güçsüzlük ya da uyuşma geliştiyse (112; boynu oynatmayın)</li>
        <li>Boyun ameliyatından sonra nefes almakta ya da yutmakta güçlük veya boyunda hızla artan şişlik geliştiyse (112)</li>
        <li>Ameliyattan sonra kol ya da bacakta yeni güçsüzlük başladıysa</li>
      </ul>
      <p class="soft"><strong>Beklemeden bir hekime başvurun:</strong></p>
      <ul class="dots redflags">
        <li>Ellerinizde yeni ve artan beceri kaybı ya da yürürken açıklanamayan dengesizlik varsa (ikisi bir aradaysa daha da önemlidir)</li>
        <li>İki elinizde birden uyuşma var ve giderek artıyorsa</li>
        <li>Nedeni açıklanamayan, yineleyen düşmeleriniz varsa</li>
        <li>Ameliyat yaranızda kızarıklık, akıntı ya da artan ağrı varsa (ameliyat ekibinizi arayın)</li>
      </ul>
      {CTA_CARD("Tanısı konmuş omurilik basısında ya da boyun ameliyatından sonra, cerrahınızın onayıyla rehabilitasyon", "boyunda omurilik basısı ya da ameliyatı sonrası (cerrah onaylı) rehabilitasyon")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(BO_SRC)}
    </div>
  </section>
</main>'''

page("boyunda-omurilik-basisi.html", "Boyunda Omurilik Basısı",
     "Ellerde beceriksizlik ve yürürken dengesizlik bir aradaysa: boyunda omurilik basısı nedir, karpal tünel ve boyun fıtığından farkı, tanı, ameliyat kararı, acil işaretler.",
     "boyunda-omurilik-basisi.html", NECK_CSS, BO_BODY, "",
     seo_title="Boyunda Omurilik Basısı: Servikal Miyelopati | İhsan Eren",
     condition="Dejeneratif servikal miyelopati", faq_items=BO_FAQ)
