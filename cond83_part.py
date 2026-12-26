# -*- coding: utf-8 -*-
# AYAK BAŞPARMAĞI KİREÇLENMESİ (halluks rijidus; Hastalık rehberi, bölge: ayak; 26 Aralık 2026).
# Egzersizler: NHS Lothian (baldır germe), Belfast HSC Trust (ayak kasları).

SV["hr_toe"] = fig(GRD +
    '<path class="fig" d="M34 26 V92 M34 92 L28 108 H80"/><path class="fig" d="M34 92 L80 104"/>'
    f'<path class="fig" d="M82 109 H106">{anim_d("M82 109 H106;M82 109 H106;M82 109 H106;M82 109 L103 98;M82 109 H106", dur="6s", kt="0;0.25;0.5;0.75;1")}</path>'
    f'<path class="fig hl" d="M80 104 L102 104">{anim_d("M80 104 L102 104;M80 104 L99 91;M80 104 L102 104;M80 104 L102 104;M80 104 L102 104", dur="6s", kt="0;0.25;0.5;0.75;1")}</path>',
    "Parmakları ayrı ayrı kaldırma")
_ex2("hr_calf", "calf", "Düz dizle baldır germe", "Duvara dönük durun. Ağrılı ayağınızı geriye alın; ayak ucunuz öne baksın, topuğunuz yerde kalsın. Baldırınızda gerilme hissedene kadar öndeki bacağınıza doğru eğilin.", "20–30 saniye tutun, günde 3–4 kez")
_ex2("hr_sol", "soleus", "Dizi bükük baldır germe", "Aynı duruşta iki dizinizi de bükün ve ağırlığınızın çoğunu arkadaki ayağınıza verin. Gerilmeyi baldırınızın alt kısmında hissedin.", "20–30 saniye tutun, günde 3–4 kez")
_ex2("hr_arch", "ff_short", "Ayak kavsini kaldırma", "Ayağınız yere düz bassın. Başparmağınızı kıvırmadan hafifçe yere bastırın; topuğunuzu oynatmadan ayak kavsinizi yükseltin, bekleyin ve bırakın.", "2 saniye tutun, 15 tekrar")
EXT["hr_toe"] = ("Parmakları ayrı ayrı kaldırma", "Oturun, ayağınız yere düz bassın. Önce başparmağınızı yerde tutup öbür dört parmağı birlikte kaldırın. Sonra küçük parmakları yerde tutup yalnız başparmağınızı ağrısız aralıkta kaldırın. İlk günlerde parmaklarınızı elinizle tutarak yardım edebilirsiniz.", "Gün içinde, ağrı artmadıkça")

HR_FAQ = [
    ("Halluks valgustan farkı ne?", "Halluks valgusta başparmak öbür parmaklara doğru eğilir ve ayağın iç kenarında çıkıntı oluşur. Halluks rijidusta ise asıl sorun eklemin bükülmemesidir; kemik çıkıntı daha çok eklemin üstündedir. İkisi bir arada da olabilir. <a href=\"halluks-valgus.html\">Halluks valgus</a> rehberimize bakabilirsiniz."),
    ("Gut hastalığından nasıl ayırt edilir?", "Gut atağı genellikle aniden başlar; eklem çok ağrılı, sıcak, şiş ve kızarık olur. Kireçlenmede ağrı yavaş gelişir ve daha çok parmak bükülünce, yani yürürken duyulur. Böyle bir atak ilk kez oluyorsa birkaç gün içinde hekime görünün; ağrı giderek artıyorsa ya da ateş, titreme veya bulantı varsa eklemde enfeksiyon olabilir, aynı gün başvurun."),
    ("Kendiliğinden geçer mi?", "Eklemdeki değişiklik geri dönmez, ama ağrı dalgalanır ve kaçınılmaz olarak kötüleşmez. Önce ayakkabı ve etkinlik düzenlenir; ameliyat ancak öbür yollar yetmezse düşünülür."),
    ("Karbon tabanlık almalı mıyım?", "Deneyebilirsiniz, ama beklentiniz ölçülü olsun. 100 kişilik bir çalışmada 12 hafta sonra gerçek tabanlık kullananların %61'i, sahte tabanlık kullananların %34'ü iyileştiğini söyledi; ağrı puanındaki fark ise 100 üzerinden yaklaşık 7 puandı. Aynı çalışmayı değerlendiren 2024 tarihli Cochrane derlemesi, farkın hastaların hissedeceği kadar büyük olmadığı sonucuna vardı."),
    ("Ameliyat ne zaman gündeme gelir?", "Ayakkabı, tabanlık, egzersiz ve ağrı kesici denendiği hâlde ağrı günlük hayatınızı bozuyorsa ortopedi hekimi değerlendirir. Seçenekler arasında kemik çıkıntının tıraşlanması ve eklemin dondurulması (füzyon) vardır; hangisinin uygun olduğu eklemin durumuna göre değişir."),
]

HR_SRC = [
    "Munteanu SE, Buldt A, Lithgow MJ, et al. " + ext("https://www.cochrane.org/evidence/CD007809_what-are-most-effective-treatments-arthritis-big-toe-excluding-surgery", "Non-surgical interventions for treating osteoarthritis of the big toe joint") + ". Cochrane Database Syst Rev. 2024;(6):CD007809.",
    "Munteanu SE, Landorf KB, McClelland JA, et al. " + ext("https://eprints.keele.ac.uk/9400/", "Shoe-stiffening inserts for first metatarsophalangeal joint osteoarthritis: a randomised trial") + ". Osteoarthritis Cartilage. 2021;29(4):480–490.",
    "Menz HB, Auhl M, Tan JM, Levinger P, Roddy E, Munteanu SE. " + ext("https://core.ac.uk/download/77982979.pdf", "Effectiveness of foot orthoses versus rocker-sole footwear for first metatarsophalangeal joint osteoarthritis: randomized trial") + ". Arthritis Care Res. 2016;68(5):581–589.",
    "NHS Fife. " + ext("https://nhsfife.org/services/all-services/podiatry-foot-health/foot-pain/hallux-limitusrigidus-osteoarthritis", "Hallux limitus/rigidus (osteoarthritis)") + ". 16 Nisan 2025.",
    "NHS Lothian. " + ext("https://policyonline.nhslothian.scot/wp-content/uploads/2023/03/Big_toe_joint_pain.pdf", "Big toe joint pain: information and self-management guide for patients") + ". Mayıs 2022.",
    "Belfast Health and Social Care Trust. " + ext("https://belfasttrust.hscni.net/service/podiatry/your-feet-your-health/msk-advice-and-support/painful-big-toe-joint/painful-big-toe-joint-hallux-limitus-rigidus-patient-information/", "Painful big toe joint (hallux limitus/rigidus): patient information") + ".",
    "West Suffolk NHS Foundation Trust. " + ext("https://www.wsh.nhs.uk/CMS-Documents/Patient-leaflets/TraumaandOrthopaedics/5420-2-Hallux-Rigidus.pdf", "Hallux rigidus or arthritis of the big toe") + ". Mart 2021.",
    "NHS. " + ext("https://www.nhs.uk/conditions/gout/", "Gout") + ". 24 Ağustos 2023.",
]

HR_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Hastalık rehberi</p>
    <h1>Ayak başparmağı kireçlenmesi (halluks rijidus)</h1>
    <p class="lede">Yürürken adımınızı iterken ayak başparmağınızın kökünde ağrı mı var? Parmağınız eskisi gibi yukarı bükülmüyor mu? Ayağın en sık kireçlenen eklemi burasıdır. Eklemi eski hâline döndüren bir tedavi yok, ama doğru ayakkabı ve birkaç alışkanlık değişikliği yürümeyi kolaylaştırabilir.</p>
    <p class="meta">Son güncelleme: 26 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>~%8</b><span>50 yaş üstünde yakınma veren başparmak kireçlenmesi görülme oranı</span></div>
        <div class="stat"><b>%72</b><span>Bu kişilerde yürüme ve hareket güçlüğü bildirenlerin oranı</span></div>
        <div class="stat"><b>6 hafta</b><span>Kendi kendine önlemlerle düzelmezse bir uzmana görünmek için önerilen süre</span></div>
        <div class="stat"><b>6 çalışma</b><span>Ameliyatsız tedaviler için 2024 Cochrane derlemesindeki toplam araştırma sayısı; kanıt hâlâ sınırlı</span></div>
      </div>
    </div>
  </section>

  <section id="nedir">
    <div class="wrap two">
      <div>
        <h2>Nedir, ne hissedilir?</h2>
        <p class="soft">Başparmağın köküyle ayak tarak kemiği arasındaki eklemin kireçlenmesidir. Hareket azaldığında “halluks limitus”, eklem neredeyse hiç bükülmediğinde “halluks rijidus” denir.</p>
        <ul class="dots">
          <li>En çok parmak bükülünce, yani adımı iterken duyulan ağrı</li>
          <li>Eklemde tutukluk; bazı kişilerde ağrısız tutukluk</li>
          <li>Eklemin üstünde sert çıkıntı, şişlik ve ayakkabı vurması</li>
          <li>Yük öbür tarafa kaydığı için ayağın başka yerlerinde ağrı</li>
        </ul>
      </div>
      <div>
        <h2>Neden olur?</h2>
        <ul class="dots">
          <li>Çoğu zaman belirgin bir neden bulunamaz</li>
          <li>Geçmişte parmakta burkulma ya da kırık</li>
          <li>Bazı ayak yapıları ve ailede benzer sorun</li>
          <li>Gut ve romatoid artrit gibi iltihaplı hastalıklar</li>
        </ul>
        <p class="soft">Tanı genellikle yakınmanız ve ayak muayenesiyle konur. Röntgen çoğu kişide gerekmez; daha çok ameliyat düşünülüyorsa istenir.</p>
      </div>
    </div>
  </section>

  <section id="ayakkabi">
    <div class="wrap">
      <p class="eyebrow">İlk adım</p>
      <h2>Ayakkabınıza bakın</h2>
      <div class="kinds">
        <div class="kind"><h3>Taban</h3><dl><dt>Aranan</dt><dd>Ön kısmı kolay bükülmeyen, sert taban. Ayakkabının ön kısmı elinizde kolayca bükülüyorsa parmağınızı da büker.</dd></dl></div>
        <div class="kind"><h3>Kavisli (rocker) taban</h3><dl><dt>Aranan</dt><dd>Yandan bakınca ucu yerden hafif kalkık taban, parmağı bükmeden öne yuvarlanmanızı sağlar. 102 kişilik bir çalışmada tabanlıkla benzer ağrı azalması görüldü, ama yan etki daha sıktı (%39'a karşı %16); yeni başlayan bel ağrısı da bunlar arasındaydı.</dd></dl></div>
        <div class="kind"><h3>Burun</h3><dl><dt>Aranan</dt><dd>Geniş ve yüksek burun, eklemin üstüne denk gelen dikişi olmayan yüz. Sivri burunlu modellerden kaçının.</dd></dl></div>
        <div class="kind"><h3>Topuk</h3><dl><dt>Aranan</dt><dd>1–2 cm kadar alçak topuk ve bağcık gibi ayağı tutan bir bağlama. Yüksek topuk parmağı bükülü tutar.</dd></dl></div>
      </div>
    </div>
  </section>

  <section id="tedavi">
    <div class="wrap">
      <h2>Başka neler yapılabilir?</h2>
      <ul class="dots">
        <li><strong>Etkinliği değiştirin, bırakmayın:</strong> alevlenmede koşu ve zıplama yerine bir süre bisiklet ya da yüzme seçebilirsiniz.</li>
        <li><strong>Sıcak ya da soğuk:</strong> beze sarılı olarak en çok 15 dakika; uygulamalar arasında birkaç saat bırakın. Diyabetiniz, dolaşım bozukluğunuz ya da ayağınızda his kaybı varsa uygulamayın.</li>
        <li><strong>Ağrı kesici:</strong> parasetamol ya da ağrı kesici jel yardımcı olabilir. Sizin için uygun olanı eczacınıza ya da hekiminize sorun.</li>
        <li><strong>Tabanlık:</strong> kavis destekli ve sertleştirici tabanlıkların sahte tabanlığa üstünlüğü, hastanın hissedeceği büyüklükte bulunmadı; yine de bazı kişiler rahatladığını söylüyor.</li>
        <li><strong>Eklem içi iğne:</strong> 151 kişilik bir çalışmada tek doz hyalüronik asit, sahte iğneden daha iyi sonuç vermedi.</li>
      </ul>
    </div>
  </section>

  <section id="egzersizler">
    <div class="wrap">
      <p class="eyebrow">Evde egzersiz</p>
      <h2>Baldır ve ayak kasları için dört egzersiz</h2>
      <p class="soft">Hareketler İskoçya ve Kuzey İrlanda'daki sağlık kurumlarının hasta broşürlerinden alındı; egzersizin bu eklemdeki etkisini gösteren güçlü araştırma yok. Başparmağınızı ağrıya karşı zorlayarak bükmeyin. Bir hareket ağrınızı artırıyor ya da yeni ağrı yapıyorsa bırakın ve danışın.</p>
      {ex_grid(["hr_calf", "hr_sol", "hr_arch", "hr_toe"], "ex four")}
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(HR_FAQ)}
    </div>
  </section>

  <section id="uyari">
    <div class="wrap">
      <h2>Ne zaman hekime başvurmalı?</h2>
      <p class="soft"><strong>Aynı gün hekime ya da acil servise başvurun:</strong></p>
      <ul class="dots redflags">
        <li>Eklemde aniden başlayan ağrı ve şişlikle birlikte ateş, titreme, bulantı ya da giderek artan ağrı varsa (eklemde enfeksiyon olabilir)</li>
        <li>Diyabetiniz varsa ve ayağınızda yara, kızarıklık, sıcaklık ya da renk değişikliği geliştiyse</li>
        <li>Yaralanmadan sonra ayağınızın üzerine basamıyorsanız</li>
      </ul>
      <p class="soft"><strong>Hekiminizden görüş alın:</strong></p>
      <ul class="dots redflags">
        <li>Eklem ilk kez aniden kızarıp şiştiyse, birkaç gün içinde (gut olabilir)</li>
        <li>Altı haftalık önlemlere karşın ağrı sürüyor ya da artıyorsa</li>
      </ul>
      {CTA_CARD("Ayak başparmağınızdaki ağrı ve tutukluk", "ayak başparmağı kireçlenmesi (halluks rijidus)")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(HR_SRC)}
    </div>
  </section>
</main>'''

page("ayak-basparmagi-kireclenmesi.html", "Ayak Başparmağı Kireçlenmesi",
     "Yürürken ayak başparmağının kökünde ağrı ve tutukluk: halluks rijidus nedir, guttan farkı, hangi ayakkabı ve tabanlık, dört egzersiz ve uyarı işaretleri.",
     "ayak-basparmagi-kireclenmesi.html", NECK_CSS, HR_BODY, "",
     seo_title="Ayak Başparmağı Kireçlenmesi: Halluks Rijidus | İhsan Eren",
     condition="Halluks rijidus", faq_items=HR_FAQ)
