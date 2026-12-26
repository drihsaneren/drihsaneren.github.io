# -*- coding: utf-8 -*-
# DİZ KAPAĞI BURSİTİ (prepatellar; Hastalık rehberi, bölge: diz; 26 Aralık 2026). Egzersizler: Kaiser/Ignite bo1589 (24 Eylül 2026).
_ex2("pb_slide", "hslide", "Topuk kaydırma", "Sırtüstü yatın, etkilenmeyen dizinizi bükün. Etkilenen bacağınızın topuğunu yatakta kaydırarak kalçanıza doğru çekin; dizinizi rahat ettiğiniz kadar bükün, bekleyin ve yavaşça uzatın. Diz kapağının önünde gerilme artıyorsa daha az bükün.", "6 saniye, 8–12 tekrar")
_ex2("pb_quad", "quad", "Havluya bastırma", "Bacağınız düz, dizinizin altında küçük bir havlu rulosu olsun. Uyluğunuzun ön kasını sıkıp dizinizin arkasını havluya bastırın, sonra gevşeyin.", "6 saniye, 8–12 tekrar")
_ex2("pb_slr", "slr", "Düz bacak kaldırma", "Sırtüstü yatın, öbür dizinizi bükebilirsiniz. Uyluğunuzu sıkıp dizinizi düz tutarak bacağınızı, topuğunuz yerden yaklaşık 30 cm yükselene kadar kaldırın. Bekleyin, yavaşça indirin.", "6 saniye, 8–12 tekrar")

PB_FAQ = [
    ("Dizimde su mu toplandı?", "Bir bakıma, ama eklemin içinde değil. Sıvı, diz kapağı ile deri arasındaki küçük kaymayı kolaylaştıran keseciktedir. Bu kesecik eklemle bağlantılı değildir; bu yüzden diz ekleminin kendisi çoğunlukla sağlamdır."),
    ("Şişliği iğneyle boşaltmak gerekir mi?", "Çoğu zaman hayır. Enfeksiyondan ya da guttan kuşkulanılıyorsa sıvı alınıp incelenir. Şişlik çok rahatsız ediyorsa da boşaltılabilir, ama yeniden dolabilir ve işlemin küçük bir enfeksiyon riski vardır. Kendiniz asla delmeyin."),
    ("Kortizon iğnesi olur mu?", "Uzun süren ve enfekte olmadığı kesinleşmiş olgularda hekiminiz düşünebilir. Enfeksiyon varken yapılmaz."),
    ("İşim diz üstünde çalışmayı gerektiriyor, ne yapmalıyım?", "Şişlik ve ağrı varken diz üstüne çökmeyin. Dönerken kalın, yumuşak dizlik ya da köpük minder kullanın, dizin üstünde geçen süreyi bölün ve sık sık ayağa kalkın. Dizinizdeki sıyrıkları temizleyip kapatın."),
    ("Ne kadar sürede geçer?", "Enfekte olmayan bursit dinlenmeyle genellikle birkaç haftada yatışır. Bir iki haftalık bakıma rağmen düzelmiyorsa ya da kötüleşiyorsa hekime başvurun."),
]

PB_SRC = [
    "NHS. " + ext("https://www.nhs.uk/conditions/bursitis/", "Bursitis") + ". Son inceleme 30 Ekim 2023.",
    "Leeds Community Healthcare NHS Trust. " + ext("https://leedscommunityhealthcare.nhs.uk/our-services-a-z/musculoskeletal-msk/knee-problems/known-diagnosed-knee-problems/pre-patella-bursitis/", "Pre-patella bursitis") + ". 26 Aralık 2026'da görüldü.",
    "Patient.info. " + ext("https://patient.info/doctor/Prepatellar-bursitis", "Prepatellar bursitis (sağlık çalışanları için)") + ". 29 Nisan 2022.",
    ext("https://www.ncbi.nlm.nih.gov/books/NBK557508/", "Prepatellar bursitis") + ". StatPearls.",
    "Kaiser Permanente. " + ext("https://healthy.kaiserpermanente.org/health-wellness/health-encyclopedia/he.Knee-Prepatellar-Bursitis-Exercises.bo1589", "Knee (prepatellar) bursitis: exercises") + ". 24 Eylül 2026.",
]

PB_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Hastalık rehberi</p>
    <h1>Diz kapağı bursiti: dizin önünde yumuşak şişlik</h1>
    <p class="lede">Diz kapağınızın önünde yumurta gibi, yumuşak bir şişlik mi belirdi? Fayans döşemek, temizlik ya da bahçe işi gibi uzun süre diz üstünde kalmak ya da dizin üstüne düşmek, diz kapağının önündeki kaydırıcı keseciği şişirebilir. Çoğu dinlenmeyle geçer; ama yaklaşık üçte birinde işin içinde enfeksiyon vardır ve onu ayırmak önemlidir.</p>
    <p class="meta">Son güncelleme: 26 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="callout"><p><strong>Önce bunu kontrol edin:</strong> diz kapağının önü kızarık, sıcak ve giderek daha ağrılıysa, yakınında bir yara ya da sıyrık varsa veya ateşiniz, titremeniz varsa aynı gün hekime ya da acil servise gidin. Enfekte bursit antibiyotik gerektirir.</p></div>
      <div class="stats" style="margin-top:20px">
        <div class="stat"><b>Yaklaşık %30</b><span>Bu bursitlerin mikroplu (enfekte) olan bölümü</span></div>
        <div class="stat"><b>40–60 yaş</b><span>En sık görüldüğü dönem; hastaların çoğu erkek</span></div>
        <div class="stat"><b>10 dakika</b><span>Bir seferde buz süresi; gün içinde birkaç saatte bir</span></div>
        <div class="stat"><b>1–2 hafta</b><span>Bu sürede düzelme yoksa hekime başvurun</span></div>
      </div>
    </div>
  </section>

  <section id="nedir">
    <div class="wrap two">
      <div>
        <h2>Nasıl fark edilir?</h2>
        <ul class="dots">
          <li>Diz kapağının tam önünde, sınırları belli, yumuşak şişlik</li>
          <li>Dokununca ve diz üstüne çökünce ağrı</li>
          <li>Dizi tam bükerken gerginlik; düz tutarken rahatlık</li>
          <li>Uzun süredir varsa şiş ama ağrısız olabilir</li>
        </ul>
        <p class="soft">Şişlik dizin arkasındaysa <a href="baker-kisti.html">Baker kisti</a>, dizin bütünü şişse eklem içi bir neden daha olasıdır.</p>
      </div>
      <div>
        <h2>Neden olur?</h2>
        <ul class="dots">
          <li>Uzun süre ya da tekrar tekrar diz üstünde çalışmak (döşemeci, çatı ustası, bahçıvan, temizlikçi)</li>
          <li>Dizin üstüne düşmek ya da darbe almak</li>
          <li>Kesik ya da sıyrıktan giren mikrop</li>
          <li>Gut ya da romatoid artrit</li>
        </ul>
        <p class="soft">Çocuklarda, diyabeti olanlarda, kortizon kullananlarda ve bağışıklığı zayıf olanlarda mikroplu bursit olasılığı daha yüksektir.</p>
      </div>
    </div>
  </section>

  <section id="tani">
    <div class="wrap">
      <h2>Tanı nasıl konur?</h2>
      <p class="soft">Çoğunlukla muayene yeter. Enfeksiyon belirtileri her zaman belirgin olmadığı için, kuşku varsa hekim iğneyle sıvı alıp mikrop, iltihap hücresi ve gut kristali yönünden inceletir. Düşme ya da darbe varsa kırık için röntgen çekilebilir.</p>
    </div>
  </section>

  <section id="tedavi">
    <div class="wrap">
      <p class="eyebrow">Tedavi</p>
      <h2>Yükü kaldırın, keseciği sakinleştirin</h2>
      <div class="kinds">
        <div class="kind"><h3>Diz üstünden inmek</h3><dl><dt>İlk adım</dt><dd>Şişlik geçene kadar diz üstüne çökmeyin. Dizinizi tümüyle hareketsiz bırakmanız gerekmez; düz zeminde yürüyebilirsiniz.</dd></dl></div>
        <div class="kind"><h3>Buz</h3><dl><dt>Nasıl?</dt><dd>Havluya sarılı buzu 10 dakika kadar uygulayın, gün içinde birkaç saatte bir yineleyin. Buzu çıplak deriye koymayın.</dd></dl></div>
        <div class="kind"><h3>Ağrı kesici</h3><dl><dt>Dikkat</dt><dd>Parasetamol ya da ibuprofen gibi ilaçların size uygun olup olmadığını eczacınıza ya da hekiminize sorun; mide, böbrek, kalp hastalığında ve kan sulandırıcı kullananlarda ibuprofen sakıncalı olabilir.</dd></dl></div>
        <div class="kind"><h3>Enfeksiyon varsa</h3><dl><dt>Antibiyotik</dt><dd>Genellikle en az 7 gün. Birkaç günde düzelme yoksa ya da genel durum bozuksa hastanede tedavi gerekebilir.</dd></dl></div>
        <div class="kind"><h3>Uzun sürerse</h3><dl><dt>Seçenekler</dt><dd>Sıvının boşaltılması, enfeksiyon dışlandıktan sonra kortizon iğnesi; çok seyrek olarak keseciğin ameliyatla alınması.</dd></dl></div>
      </div>
    </div>
  </section>

  <section id="egzersizler">
    <div class="wrap">
      <p class="eyebrow">Evde egzersiz</p>
      <h2>Dizin üstüne çökmeden üç hareket</h2>
      <p class="soft">Amaç şişliği eritmek değil, dizin hareketini ve uyluk gücünü korumaktır. Enfeksiyon kuşkusu varken yapmayın; ilk ağrılı günler geçince başlayın. Ağrı ya da şişlik artarsa bırakın.</p>
      {ex_grid(["pb_slide", "pb_quad", "pb_slr"])}
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(PB_FAQ)}
    </div>
  </section>

  <section id="uyari">
    <div class="wrap">
      <h2>Ne zaman hekime başvurmalı?</h2>
      <p class="soft"><strong>Acil servise gidin:</strong></p>
      <ul class="dots redflags">
        <li>Dizinizi hiç oynatamıyorsanız ya da üstüne basamıyorsanız, özellikle ateş de varsa (eklem iltihabı olabilir)</li>
        <li>Kızarıklık bacağa doğru yayılıyorsa ya da ateşle birlikte kendinizi çok kötü hissediyorsanız</li>
        <li>Düşme ya da darbeden sonra dizde şekil bozukluğu varsa ya da bacağınızı düz kaldıramıyorsanız</li>
      </ul>
      <p class="soft"><strong>Aynı gün hekime başvurun:</strong></p>
      <ul class="dots redflags">
        <li>Şişlik kızarık, sıcak ya da hızla büyüyorsa; yakınında yara varsa; ateş ya da titreme varsa</li>
        <li>Diyabetiniz varsa, kortizon ya da bağışıklığı baskılayan ilaç kullanıyorsanız ve şişlik yeni çıktıysa</li>
        <li>Çocukta diz kapağının önünde yeni bir şişlik varsa</li>
      </ul>
      <p class="soft"><strong>Birkaç gün içinde başvurun:</strong></p>
      <ul class="dots redflags">
        <li>Bir iki haftalık bakıma rağmen düzelme yoksa ya da şişlik sık yineliyorsa</li>
      </ul>
      {CTA_CARD("Diz kapağı bursitinden sonra hareket, güç ve işe dönüş", "diz kapağı bursiti")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(PB_SRC)}
    </div>
  </section>
</main>'''

page("diz-bursiti.html", "Diz Kapağı Bursiti",
     "Diz kapağının önünde yumuşak şişlik: prepatellar bursit neden olur, enfeksiyondan nasıl ayrılır, buz, dizlik, tedavi seçenekleri ve üç hareket.",
     "diz-bursiti.html", NECK_CSS, PB_BODY, "",
     seo_title="Diz Kapağı Bursiti: Dizin Önünde Şişlik | İhsan Eren",
     condition="Prepatellar bursit", faq_items=PB_FAQ)
