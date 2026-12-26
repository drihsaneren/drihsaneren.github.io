# -*- coding: utf-8 -*-
# GUT HASTALIĞI (Hastalık rehberi, bölge: genel; 26 Aralık 2026). İlaç dozu yazılmaz; NICE atak sırasında/arasında özel egzersiz tarif etmediği için egzersiz bölümü yok.

GU_FAQ = [
    ("Ürik asidim yüksek ama hiç atak geçirmedim. Gut muyum?", "Hayır. Kanında ürik asit yüksek olan pek çok kişide gut gelişmez. Tanı, tipik atak ile birlikte konur. Sonucunuzu hekiminizle konuşun; böbrek, tansiyon ve kullandığınız ilaçlar da değerlendirilir."),
    ("Atak sırasında ürik asidim normal çıktı. Gut olmadığı anlamına mı gelir?", "Hayır. Atak sırasında kandaki ürik asit düşebilir. Şüphe sürüyorsa ölçüm, atak yatıştıktan en az iki hafta sonra yinelenir."),
    ("Diyetle geçer mi?", "Tek başına yetmesi beklenmez. NICE kılavuzuna göre belirli bir diyetin atakları önlediğini ya da ürik asidi düşürdüğünü gösteren yeterli kanıt yok. Dengeli beslenmek, fazla kiloyu yavaş yavaş vermek ve alkolü sınırlamak yine de önerilir; hızlı zayıflama diyetlerinden kaçının."),
    ("Ürik asit düşürücü ilacı atak geçince bırakabilir miyim?", "Hekiminize sormadan bırakmayın. Bu ilaçlar kristalleri zamanla eritir ve yakınma yokken de sürdürülmesi gerekir. Başlangıç döneminde atak olabilir; bu, ilacın işe yaramadığı anlamına gelmez. Hekiminiz bu dönem için koruyucu ilaç önerebilir."),
    ("Gut varken egzersiz yapabilir miyim?", "Ataklar arasında evet; düzenli hareket önerilir. Atak sırasında ise eklemi dinlendirin ve üzerine yük vermeyin. Ağrı ve şişlik geçince yürüyüş, yüzme ya da bisiklet gibi eklemi zorlamayan hareketlerle yavaş yavaş dönebilirsiniz."),
]

GU_SRC = [
    "National Institute for Health and Care Excellence. " + ext("https://www.nice.org.uk/guidance/NG219/chapter/recommendations", "Gout: diagnosis and management (NG219)") + ". 9 Haziran 2022.",
    "NHS. " + ext("https://www.nhs.uk/conditions/gout/", "Gout") + ". 24 Ağustos 2023.",
    "Neilson J, Bonnon A, Dickson A, Roddy E. " + ext("https://keele-repository.worktribe.com/OutputFile/463967", "Gout: diagnosis and management: summary of NICE guidance") + ". BMJ. 2022;378:o1754.",
    "Abhishek A, Roddy E, Doherty M. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC6297580", "Gout – a guide for the general and acute physicians") + ". Clin Med (Lond). 2017;17(1):54–59.",
    "Underwood M. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC1473078", "Diagnosis and management of gout") + ". BMJ. 2006;332(7553):1315–1319.",
]

GU_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Hastalık rehberi</p>
    <h1>Gut hastalığı: ani eklem ağrısı</h1>
    <p class="lede">Ayak başparmağınız bir gecede kızarıp şişti, çarşafın değmesine bile dayanamıyor musunuz? Bu, gut atağının tipik tablosudur. Atak geçince hastalık bitmiş sayılmaz; ama gut, doğru tedaviyle atakları önlenebilen bir eklem hastalığıdır.</p>
    <p class="meta">Son güncelleme: 26 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>~%2,5</b><span>Birleşik Krallık'ta gut görülme oranı</span></div>
        <div class="stat"><b>1–2 hafta</b><span>Tedavi edilmeyen bir atağın genellikle sürdüğü zaman</span></div>
        <div class="stat"><b>6 mg/dl</b><span>Ürik asit düşürücü tedavide hedeflenen üst sınır; bazı kişilerde daha düşük tutulur</span></div>
        <div class="stat"><b>2 hafta</b><span>Atak sırasında normal çıkan ürik asit, atak yatıştıktan en az bu kadar sonra yeniden ölçülür</span></div>
      </div>
    </div>
  </section>

  <section id="nedir">
    <div class="wrap two">
      <div>
        <h2>Nedir, ne hissedilir?</h2>
        <p class="soft">Kanda uzun süre yüksek kalan ürik asit, eklemde iğne biçiminde kristaller oluşturabilir. Bağışıklık sistemi bu kristallere tepki verince eklem aniden iltihaplanır.</p>
        <ul class="dots">
          <li>Saatler içinde artan, çok şiddetli ağrı</li>
          <li>Eklemde sıcaklık, şişlik ve kızarıklık; koyu tenlilerde kızarıklık zor fark edilebilir</li>
          <li>En sık ayak başparmağının kökü; ayak bileği, diz, el bileği ve dirsek de tutulabilir</li>
          <li>Yıllar içinde kulak, parmak ya da dirsekte deri altında sert yumrular (tofüs)</li>
        </ul>
      </div>
      <div>
        <h2>Kimlerde daha sık?</h2>
        <ul class="dots">
          <li>Erkeklerde ve menopozdan sonra kadınlarda</li>
          <li>Ailesinde gut olanlarda</li>
          <li>Böbrek hastalığı, yüksek tansiyon, diyabet ya da fazla kilosu olanlarda</li>
          <li>İdrar söktürücü ve bazı tansiyon ilaçlarını kullananlarda (ilacınızı kendiliğinizden bırakmayın)</li>
        </ul>
        <p class="soft">Atağı tetikleyebilenler: çok alkol ya da çok ağır bir öğün, susuz kalma, ateşli hastalık, eklem yaralanması.</p>
      </div>
    </div>
  </section>

  <section id="tani">
    <div class="wrap">
      <h2>Tanı nasıl konur?</h2>
      <p class="soft">Hekiminiz yakınmanızı dinler, eklemi muayene eder ve kanda ürik asit ölçümü ister. Tanı belirsizse eklemden ince iğneyle sıvı alınıp kristal aranabilir; ultrason, röntgen ya da özel bir tomografi yardımcı olabilir. Kızarık ve şiş eklemde hekimin önce dışlaması gereken durum, eklem içi enfeksiyondur.</p>
      <p class="soft">Başparmak ağrınız ani değil de yürürken ve yavaş yavaş artıyorsa <a href="ayak-basparmagi-kireclenmesi.html">başparmak kireçlenmesi</a> daha olasıdır.</p>
    </div>
  </section>

  <section id="atak">
    <div class="wrap">
      <p class="eyebrow">Atak sırasında</p>
      <h2>İlk günlerde ne yapmalı?</h2>
      <div class="kinds">
        <div class="kind"><h3>İlaç</h3><dl><dt>Hekim seçer</dt><dd>İltihap giderici ağrı kesici, kolşisin ya da kısa süreli kortizon. Hangisinin uygun olduğu böbrek, mide ve kalp hastalıklarınıza göre değişir. Hekiminiz atak için size önceden ilaç yazdıysa, tarif ettiği biçimde hemen başlayın; size yazılmamış bir ilacı kullanmayın. Ürik asit düşürücü ilaç kullanıyorsanız atak sırasında kesmeyin.</dd></dl></div>
        <div class="kind"><h3>Dinlendirme</h3><dl><dt>Nasıl?</dt><dd>Eklemi yüksekte tutun, üzerine yük vermeyin. Gece örtünün değmemesi için ayağınızı açıkta bırakabilirsiniz.</dd></dl></div>
        <div class="kind"><h3>Soğuk</h3><dl><dt>Nasıl?</dt><dd>Havluya sarılı buz paketi, her seferinde en çok 20 dakika. Ayağınızda his kaybı ya da dolaşım bozukluğu varsa uygulamayın.</dd></dl></div>
        <div class="kind"><h3>Su</h3><dl><dt>Nasıl?</dt><dd>Bol su için. Kalp ya da böbrek hastalığı nedeniyle sıvınız kısıtlandıysa hekiminizin söylediği miktarı aşmayın.</dd></dl></div>
      </div>
    </div>
  </section>

  <section id="uzun">
    <div class="wrap">
      <p class="eyebrow">Uzun dönem</p>
      <h2>Yeni atakları önlemek</h2>
      <p class="soft">Gut uzun süreli bir hastalıktır. Ürik asit düşürücü tedavi özellikle şu durumlarda önerilir: sık ya da zorlayan ataklar, orta ve ileri böbrek hastalığı, idrar söktürücü kullanımı, tofüs ya da süregen gut iltihabı. Diğer kişilerde de ilk ataktan sonra bir seçenek olarak konuşulabilir.</p>
      <ul class="dots">
        <li>Tedavi genellikle atak yatıştıktan en az 2–4 hafta sonra, düşük dozla başlar; ataklar çok sıksa atak sırasında da başlanabilir</li>
        <li>Doz, kan ölçümlerine göre hedefe ulaşana kadar yavaş yavaş ayarlanır</li>
        <li>Hedefe ulaşınca yılda bir ölçüm düşünülebilir</li>
      </ul>
      <h2 style="margin-top:28px">Günlük hayat</h2>
      <ul class="dots">
        <li>Ataklar arasında düzenli hareket edin; eklemi çok zorlayan yoğun egzersizden kaçının</li>
        <li>Fazla kilonuz varsa yavaş yavaş verin</li>
        <li>Alkolü ve şekerli içecekleri sınırlayın</li>
        <li>Geniş ve yumuşak burunlu ayakkabı giyin</li>
      </ul>
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(GU_FAQ)}
    </div>
  </section>

  <section id="uyari">
    <div class="wrap">
      <h2>Ne zaman hekime başvurmalı?</h2>
      <p class="soft"><strong>Aynı gün hekime ya da acil servise başvurun:</strong></p>
      <ul class="dots redflags">
        <li>Sıcak ve şiş eklemle birlikte ateş, titreme, bulantı ya da belirgin hâlsizlik varsa (eklemde enfeksiyon olabilir; gut tanınız olsa bile)</li>
        <li>Sıcak ve şiş eklemde ağrı giderek kötüleşiyorsa</li>
        <li>İlk kez bir ekleminiz aniden çok ağrılı, sıcak ve şiş olduysa; özellikle başparmak dışındaysa ya da üzerine basamıyorsanız</li>
        <li>Protezli bir ekleminiz aniden ağrıyıp şiştiyse</li>
        <li>Eklem sıcak ve şişken bağışıklığınızı baskılayan bir ilaç kullanıyorsanız ya da eklemin yakınında açık yara varsa</li>
      </ul>
      <p class="soft"><strong>Birkaç gün içinde hekime görünün:</strong></p>
      <ul class="dots redflags">
        <li>Başparmağınızda bu tablo ilk kez olduysa ve yukarıdaki uyarı işaretleri yoksa</li>
        <li>Tedaviye karşın atak iki gün içinde hafiflemeye başlamadıysa</li>
        <li>Ataklarınız sıklaşıyorsa ya da deri altında yumrular oluştuysa</li>
      </ul>
      {CTA_CARD("Ataklar arasında hareket kısıtlılığı ve güç kaybı", "gut atakları sonrası eklem hareketi ve güçlendirme")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(GU_SRC)}
    </div>
  </section>
</main>'''

page("gut-hastaligi.html", "Gut Hastalığı",
     "Ayak başparmağında ani ağrı, şişlik ve kızarıklık: gut nedir, atak sırasında ne yapılır, ürik asit hedefi ve diyet hakkında kanıtlar, ne zaman acildir?",
     "gut-hastaligi.html", NECK_CSS, GU_BODY, "",
     seo_title="Gut Hastalığı: Belirtiler, Atak ve Ürik Asit | İhsan Eren",
     condition="Gut hastalığı", faq_items=GU_FAQ)
