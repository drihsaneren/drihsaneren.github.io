# -*- coding: utf-8 -*-
# POLİMİYALJİ ROMATİKA (Hastalık rehberi, bölge: genel; 26 Aralık 2026). Kaynaklar: NHS, Arthritis UK, AAFP 2022, J Intern Med 2022. İlaç dozu yazılmaz.
_ex2("py_wslide", "wslide", "Duvarda kaydırma", "Yüzünüz duvara dönük durun, ön kollarınızı duvara yaslayın. Kollarınızı duvarda yavaşça yukarı kaydırın, rahat ettiğiniz en yüksek yerde bir nefes bekleyip indirin. Sabah tutukluğunuz çözüldükten sonra yapın.", "5–10 tekrar, günde 1–2 kez")
_ex2("py_scap", "scap", "Kürek kemiklerini yaklaştırma", "Dik oturun ya da durun. Omuzlarınızı kulaklarınıza kaldırmadan kürek kemiklerinizi birbirine yaklaştırın, bekleyin ve bırakın.", "3–5 saniye, 5–10 tekrar")
_ex2("py_sts", "sts", "Sandalyeden kalkıp oturma", "Sağlam bir sandalyenin önüne doğru oturun. Öne eğilip kalkın, yavaşça oturun. Zorlanıyorsanız ellerinizden destek alın ya da sandalyeye sert bir minder koyup yükseltin.", "5–10 tekrar, günde 1–2 kez")
_ex2("py_walk", "walk", "Yürüyüş", "Rahat bir tempoda, kısa sürelerle yürüyün. İyi günlerinizde birkaç dakika ekleyin, kötü günlerinizde kısaltın ama tümüyle bırakmayın.", "Günde birkaç kısa yürüyüş; süreyi yavaş yavaş artırın")

PY_FAQ = [
    ("Kaslarım ağrıyor, kaslarım mı hasta?", "Hayır. Adı “çok kas ağrısı” demektir, ama iltihap asıl olarak omuz ve kalça çevresindeki eklemlerde ve keseciklerdedir. Kas enzimi testinin (CK) normal çıkması da bunu destekler."),
    ("Tedavi ne kadar sürer?", "Yakınmalar tedaviyle çoğu kişide birkaç gün içinde azalır; ama ilaç genellikle yaklaşık iki yıl, azaltılarak kullanılır. Hastaların yarısına varan bölümünde doz azaltılırken ya da tedavi bitince yakınmalar geri gelebilir. Bu durumda dozu kendiniz değiştirmeyin, hekiminizi arayın."),
    ("Kendimi iyi hissediyorum, kortizonu bırakabilir miyim?", "Kendi başınıza hayır. Kortizon kullanırken vücut kendi kortizolünü üretmeyi azaltır; ilacı birden kesmek sizi çok hasta edebilir. Doz, hekiminizin planıyla basamak basamak azaltılır."),
    ("Egzersiz hastalığı iyileştirir mi?", "Bunu gösteren bir çalışma yok; tedavinin temeli ilaçtır. Uluslararası kılavuz (EULAR/ACR 2015) yine de kişiye özel egzersizin düşünülebileceğini söylüyor. Amaç omuz hareketini, bacak gücünü ve dengeyi korumaktır; kortizon kemikleri zayıflatabildiği için bu daha da önemlidir."),
    ("Fibromiyaljiden farkı ne?", "Fibromiyalji her yaşta başlayabilir ve kan testlerinde iltihap göstermez. Polimiyalji ise 50 yaşından sonra, genellikle birkaç gün ya da hafta içinde başlar ve hastaların yaklaşık %90'ında kanda iltihap değerleri yüksektir. <a href=\"fibromiyalji.html\">Fibromiyalji rehberine</a> bakabilirsiniz."),
]

PY_SRC = [
    "NHS. " + ext("https://www.nhs.uk/conditions/polymyalgia-rheumatica/", "Polymyalgia rheumatica") + " ve " + ext("https://www.nhs.uk/conditions/polymyalgia-rheumatica/treatment", "tedavi sayfası") + ". Son inceleme 23 Nisan 2023.",
    "Arthritis UK. " + ext("https://www.arthritis-uk.org/information-and-support/understanding-arthritis/conditions/polymyalgia-rheumatica-pmr/", "Polymyalgia rheumatica (PMR)") + ". 26 Aralık 2026'da görüldü.",
    ext("https://www.aafp.org/pubs/afp/issues/2022/1000/polymyalgia-rheumatica-giant-cell-arteritis.html", "Polymyalgia rheumatica and giant cell arteritis: rapid evidence review") + ". Am Fam Physician. 2022;106(4):420–426.",
    "Lundberg IE, Sharma A, Turesson C, Mohammad AJ. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC9796644", "An update on polymyalgia rheumatica") + ". J Intern Med. 2022;292(5):717–732.",
    "Northern Care Alliance NHS. " + ext("https://www.northerncarealliance.nhs.uk/patient-information/patient-leaflets/rheumatology-steroid-induced-adrenal-insufficiency-and-adrenal-crisis-rheumatology-patients", "Steroid-induced adrenal insufficiency and adrenal crisis in rheumatology patients") + ".",
    "Weddell J, Hider SL, Mallen CD, Muller S. " + ext("https://link.springer.com/article/10.1007/s00296-021-05036-6", "What non-pharmacological treatments do people with polymyalgia rheumatica try: results from the PMR Cohort Study") + ". Rheumatol Int. 2022;42(2):285–290 (EULAR/ACR önerisini ve egzersiz çalışması bulunmadığını aktarır).",
]

PY_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Hastalık rehberi</p>
    <h1>Polimiyalji romatika: 50 yaşından sonra gelen omuz ve kalça tutukluğu</h1>
    <p class="lede">Sabahları iki omzunuz ve kalçalarınız kilitlenmiş gibi mi? Kollarınızı kaldırmak, yatakta dönmek, sandalyeden kalkmak birkaç hafta içinde zorlaştı mı? 50 yaşın üzerindeyseniz bu, polimiyalji romatika olabilir. İyi haber: tedaviye çoğu zaman günler içinde yanıt verir. Dikkat edilmesi gereken: bazı kişilerde görmeyi tehdit eden bir damar iltihabı eşlik eder.</p>
    <p class="meta">Son güncelleme: 26 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="callout"><p><strong>Önce bunu bilin:</strong> yeni başlayan baş ağrısı, saçlı deride hassasiyet, çiğnerken çenede ya da dilde ağrı varsa hemen aynı gün hekime ya da acil servise gidin. Görmede bulanıklık, çift görme ya da görme kaybı varsa beklemeden acil servise gidin. Bunlar dev hücreli arterit belirtisi olabilir; tedavi gecikirse kalıcı görme kaybına ya da inmeye yol açabilir.</p></div>
      <div class="stats" style="margin-top:20px">
        <div class="stat"><b>50 yaş</b><span>Bu yaştan önce çok nadir; en sık 70–75 yaşlarında başlar</span></div>
        <div class="stat"><b>45 dakika</b><span>Sabah tutukluğu genellikle bundan uzun sürer</span></div>
        <div class="stat"><b>~2 yıl</b><span>Azaltılarak sürdürülen tedavinin olağan süresi</span></div>
        <div class="stat"><b>5'te 1</b><span>Dev hücreli arteritin eşlik ettiği hastaların yaklaşık oranı</span></div>
      </div>
    </div>
  </section>

  <section id="nedir">
    <div class="wrap two">
      <div>
        <h2>Nasıl fark edilir?</h2>
        <ul class="dots">
          <li>İki omuzda birden ağrı ve tutukluk; boyun, kalçalar ve uyluklar da etkilenebilir</li>
          <li>Sabahları ve uzun süre oturduktan sonra belirgin; hareket ettikçe açılır</li>
          <li>Saç taramak, ceket giymek, yataktan ya da sandalyeden kalkmak zorlaşır</li>
          <li>Yorgunluk, iştahsızlık, kilo kaybı, hafif ateş ya da çökkünlük eşlik edebilir</li>
        </ul>
      </div>
      <div>
        <h2>Kimde görülür?</h2>
        <ul class="dots">
          <li>50 yaş üstünde en sık görülen iltihaplı romatizmal hastalıktır</li>
          <li>Kadınlarda erkeklere göre 2–3 kat daha sıktır</li>
          <li>Kesin nedeni bilinmiyor; kalıtım ve çevrenin birlikte rol oynadığı düşünülüyor</li>
        </ul>
        <p class="soft">Yalnızca tek omuz ağrıyorsa başka bir neden daha olasıdır: <a href="donuk-omuz.html">donuk omuz</a> ya da <a href="omuz-sikismasi.html">omuz sıkışması</a> rehberlerine bakın.</p>
      </div>
    </div>
  </section>

  <section id="tani">
    <div class="wrap">
      <h2>Tanı nasıl konur?</h2>
      <p class="soft">Tek bir testi yoktur. Hekiminiz yakınmalarınızı, muayeneyi ve kan testlerini birlikte değerlendirir: iltihap değerleri (sedimantasyon ya da CRP) hastaların yaklaşık %90'ında yüksektir. Romatoid artrit, tiroit hastalığı, kas hastalıkları, kolesterol ilacına bağlı kas ağrısı, enfeksiyon ve bazı kanserler benzer yakınmalar yapabildiği için bunlar araştırılır. Omuz ultrasonu tanıyı destekleyebilir.</p>
    </div>
  </section>

  <section id="tedavi">
    <div class="wrap">
      <p class="eyebrow">Tedavi</p>
      <h2>İlaç, kemik koruması ve hareket birlikte</h2>
      <div class="kinds">
        <div class="kind"><h3>Kortizon hapı</h3><dl><dt>Temel tedavi</dt><dd>Hekiminiz düşük bir dozla başlar ve aylar içinde azaltır. Birkaç gün içinde belirgin rahatlama olmazsa tanı yeniden gözden geçirilir.</dd></dl></div>
        <div class="kind"><h3>Birden bırakmayın</h3><dl><dt>Güvenlik</dt><dd>İlacınızı ve süresini gösteren bir kart ya da not taşıyın; diş hekimi dahil size bakan herkese gösterin. Kusma nedeniyle hapı midenizde tutamıyorsanız beklemeden acil servise gidin.</dd></dl></div>
        <div class="kind"><h3>Kemik koruması</h3><dl><dt>Neden?</dt><dd>Uzun süreli kortizon kemikleri zayıflatabilir. Kemik ölçümü, kalsiyum, D vitamini ve kemik ilacı gerekip gerekmediğini hekiminize sorun.</dd></dl></div>
        <div class="kind"><h3>Enfeksiyon</h3><dl><dt>Dikkat</dt><dd>Kortizon enfeksiyona yatkınlığı artırır. Suçiçeği ya da zona geçiren biriyle temas ettiyseniz beklemeden hekiminize danışın.</dd></dl></div>
        <div class="kind"><h3>Dinlenme ve hareket dengesi</h3><dl><dt>Günlük hayat</dt><dd>Aşırısı yakınmaları artırabilir, hiç hareket etmemek tutukluğu besler. Sabah ılık duş tutukluğu azaltabilir; uzun yolda mola verip gerinin.</dd></dl></div>
      </div>
    </div>
  </section>

  <section id="egzersizler">
    <div class="wrap">
      <p class="eyebrow">Evde egzersiz</p>
      <h2>Omuz hareketini ve bacak gücünü korumak için dört hareket</h2>
      <p class="soft">Polimiyaljiye özel, çalışmalarla belirlenmiş bir egzersiz dozu yok; buradaki sayılar hafif bir başlangıç önerisidir. Tedaviniz başladıktan sonra, sabah tutukluğunuz çözülünce yapın. Ertesi gün yakınmalarınız belirgin artarsa tekrarları azaltın. Kemik erimeniz ya da kırığınız varsa önce hekiminize danışın.</p>
      {ex_grid(["py_wslide", "py_scap", "py_sts", "py_walk"], "ex four")}
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(PY_FAQ)}
    </div>
  </section>

  <section id="uyari">
    <div class="wrap">
      <h2>Ne zaman hekime başvurmalı?</h2>
      <p class="soft"><strong>Beklemeden acil servise gidin:</strong></p>
      <ul class="dots redflags">
        <li>Görmede bulanıklık, çift görme ya da bir gözde görme kaybı (kısa sürüp geçse bile)</li>
        <li>Yüzde kayma, kolda ya da bacakta güçsüzlük, konuşma bozukluğu (112'yi arayın)</li>
        <li>Kortizon kullanırken durmayan kusma ya da ishal; bayılma, kafa karışıklığı ya da aşırı halsizlik de varsa 112'yi arayın</li>
        <li>Kendinize zarar verme ya da yaşamınıza son verme düşüncesi (112'yi arayın)</li>
      </ul>
      <p class="soft"><strong>Aynı gün hekime ya da acil servise başvurun:</strong></p>
      <ul class="dots redflags">
        <li>Yeni ya da alışılmadık baş ağrısı, şakaklarda ya da saçlı deride hassasiyet</li>
        <li>Çiğnerken ya da konuşurken çenede veya dilde ağrı</li>
        <li>Kortizon kullanırken yüksek ateş</li>
        <li>Kortizon kullanırken belirgin çökkünlük, kafa karışıklığı, saldırganlık ya da olmayan şeyleri görme, duyma</li>
      </ul>
      <p class="soft"><strong>Birkaç gün içinde hekiminize görünün:</strong></p>
      <ul class="dots redflags">
        <li>İki omuzda ya da kalçada bir haftadan uzun süren ağrı ve sabah tutukluğu</li>
        <li>Tedavi altındayken yakınmaların geri gelmesi</li>
      </ul>
      {CTA_CARD("Tanısı konmuş polimiyalji romatikada omuz hareketi, güç ve denge", "polimiyalji romatika")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(PY_SRC)}
    </div>
  </section>
</main>'''

page("polimiyalji-romatika.html", "Polimiyalji Romatika",
     "50 yaşından sonra iki omuzda ve kalçada sabah tutukluğu: polimiyalji romatika nedir, tanı, tedavi süresi, kortizonla güvenlik, dört hareket ve gözü tehdit eden işaretler.",
     "polimiyalji-romatika.html", NECK_CSS, PY_BODY, "",
     seo_title="Polimiyalji Romatika: Belirtiler, Tedavi ve Egzersiz | İhsan Eren",
     condition="Polimiyalji romatika", faq_items=PY_FAQ)
