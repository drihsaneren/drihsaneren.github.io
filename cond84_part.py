# -*- coding: utf-8 -*-
# DÜŞÜK AYAK (Hastalık rehberi, bölge: ayak; 26 Aralık 2026). Egzersizler: NHS Tayside "Managing drop foot" (MS sayfası).

_DZ_SEAT = CHAIR_L + '<path class="fig" d="M46 74 L48 42"/><circle class="hd" cx="50" cy="33" r="8"/><path class="fig" d="M48 48 L56 62 L66 68"/>'
SV["dz_up"] = fig(GRD + _DZ_SEAT + '<path class="fig" d="M46 74 L80 74 L80 108"/>'
    f'<path class="fig hl" d="M80 108 L98 110">{anim_d("M80 108 L98 110;M80 108 L96 97;M80 108 L98 110")}</path>',
    "Ayak ucunu kaldırma")
SV["dz_res"] = fig(GRD + _DZ_SEAT + '<path class="fig" d="M46 74 L78 74 L78 108"/>'
    f'<path class="fig hl" d="M78 108 L98 110">{anim_d("M78 108 L98 110;M78 108 L97 102;M78 108 L98 110")}</path>'
    f'<g>{anim_t("0 0;0 -5;0 0")}<path class="fig" d="M52 72 L86 70 L84 102 L103 104"/></g>',
    "Öbür ayakla direnç")
EXT["dz_up"] = ("Ayak ucunu kaldırma", "Oturun ya da uzanın. Bacağınızı oynatmadan ayak ucunuzu ve parmaklarınızı kendinize doğru çekin, yavaşça bırakın. Ayağınız çok güçsüzse uzanarak yapın; tabanınıza doladığınız bir kemer ya da havluyla yardım edin, ama işin çoğunu kaslarınız yapsın.", "20–30 tekrar, 2–3 set")
EXT["dz_res"] = ("Öbür ayakla direnç", "Sağlam ayağınızı güçsüz ayağınızın üzerine koyun. Alttaki ayağınızın ucunu bu hafif dirence karşı kaldırın; üstteki ayak hareketi durdurmasın.", "10–20 tekrar, 3 set")
_ex2("dz_calf", "calf", "Duvarda baldır germe", "Duvara tutunun. Güçsüz bacağınızı geriye alın; dizi düz, topuğu yerde kalsın. Öndeki dizinizi baldırınızda gerilme hissedene kadar bükün. Dengeniz zayıfsa bunun yerine havluyla germeyi yapın.", "30 saniye tutun, 3 tekrar")
_ex2("dz_towel", "towelst2", "Oturarak havluyla germe", "Bacağınızı uzatarak oturun, havluyu ayağınızın ön kısmına dolayın. Ayağınızı gevşek bırakıp nazikçe kendinize doğru çekin.", "30 saniye tutun, 3 tekrar")

DZ_FAQ = [
    ("Düşük ayak kalıcı mı?", "Nedenine ve sinirin ne kadar etkilendiğine bağlıdır. Bacak bacak üstüne atmak gibi geçici bir baskıdan sonra kendiliğinden düzelebilir. Sinir hasarında iyileşme yavaştır; tam toparlanma iki yılı bulabilir. Bazı durumlarda kalıcı olur."),
    ("Bel fıtığından mı, dizdeki sinirden mi olduğu nasıl anlaşılır?", "Muayenede hangi kasların zayıfladığına ve uyuşmanın yerine bakılır; ayrım gerekirse sinir iletim testi ve EMG ile yapılır. Belden bacağa inen ağrı bel kaynaklı bir nedeni düşündürür. Evde kendi kendinize ayırmaya çalışmayın."),
    ("Ayak bileği ortezi (AFO) kullanmak kası tembelleştirir mi?", "Ortez ayağı dik açıda tutarak takılmayı azaltır. Gerekip gerekmediğine, hangi türün uygun olduğuna ve ne zaman takacağınıza sizi izleyen ekip karar verir. Egzersizle birlikte kullanılabilir."),
    ("Kilo verdikten sonra başladı, ilgisi olabilir mi?", "Olabilir. Hızlı ya da belirgin kilo kaybı, dizin dış yanından geçen siniri baskıya açık hâle getirebilir. Bacak bacak üstüne atmayı bırakın ve kilo kaybınızı da hekiminize söyleyin; istemeden kilo verdiyseniz nedeni ayrıca araştırılmalıdır."),
    ("Araba kullanabilir miyim?", "Sağ ayağınız etkilendiyse pedalları güvenle kullanamayabilirsiniz. Hekiminizle konuşmadan araç kullanmayın; ortezle pedal kullanımı da ayrıca değerlendirilmelidir."),
]

DZ_SRC = [
    "NHS. " + ext("https://www.nhs.uk/conditions/foot-drop/", "Foot drop") + ". 30 Haziran 2025.",
    "Fortier LM, Markel M, Thomas BG, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC8567814", "An update on peroneal nerve entrapment and neuropathy") + ". Orthop Rev (Pavia). 2021;13(2):24937.",
    "Lowth M, Vincent P. " + ext("https://patient.info/foot-care/foot-drop", "Foot drop") + ". Patient.info. 7 Haziran 2023.",
    "Aprile I, Tonali P, Caliandro P, et al. " + ext("https://link.springer.com/doi/10.1007/s10072-009-0010-5", "Italian multicentre study of peroneal mononeuropathy: multiperspective follow-up") + ". Neurol Sci. 2009;30(1):37–44.",
    "NHS Tayside. " + ext("https://www.nhstayside.scot.nhs.uk/OurServicesA-Z/Physiotherapy/PROD_387693", "Managing drop foot") + ".",
    "MedlinePlus. " + ext("https://medlineplus.gov/ency/article/007761.htm", "Foot drop") + ".",
    "NHS. " + ext("https://www.nhs.uk/conditions/slipped-disc/", "Slipped disc") + ". 24 Nisan 2024.",
]

DZ_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Hastalık rehberi</p>
    <h1>Düşük ayak: ayağın ucunu kaldıramamak</h1>
    <p class="lede">Yürürken ayağınızın ucu yere mi takılıyor, adım atarken dizinizi fazla mı kaldırıyorsunuz? Ayağı yukarı kaldıran kaslar zayıfladığında böyle olur. Düşük ayak bir hastalık değil, altta yatan bir nedenin belirtisidir. Önce neden bulunur, sonra takılıp düşmeyi önlemeye ve kası güçlendirmeye çalışılır.</p>
    <p class="meta">Son güncelleme: 26 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>Dizin dış yanı</b><span>Sorumlu sinir (peroneal sinir) burada derinin hemen altından geçer ve baskıya en açık yeridir</span></div>
        <div class="stat"><b>%20</b><span>Ortalama 10,9 kg veren 150 kişilik bir grupta bu sinirde sorun görülenler</span></div>
        <div class="stat"><b>90°</b><span>Ayak bileği ortezinin ayağı bacağa göre tuttuğu açı</span></div>
        <div class="stat"><b>2 yıla kadar</b><span>Sinir hasarında tam iyileşmenin sürebileceği zaman</span></div>
      </div>
    </div>
  </section>

  <section id="nedir">
    <div class="wrap two">
      <div>
        <h2>Nasıl fark edilir?</h2>
        <ul class="dots">
          <li>Ayak ucu ya da parmaklar yere sürtünür, halıya takılır</li>
          <li>Merdiven çıkar gibi diz yüksek kaldırılarak yürünür</li>
          <li>Ayak yere “şap” diye iner</li>
          <li>Topuk üzerinde yürümek zorlaşır ya da olanaksızlaşır</li>
          <li>Ayak sırtında ve bacağın dış yanında uyuşma olabilir</li>
        </ul>
        <p class="soft">Çoğu zaman tek ayaktadır. İki ayakta birden olması başka nedenleri düşündürür.</p>
      </div>
      <div>
        <h2>Neden olur?</h2>
        <ul class="dots">
          <li><strong>Dizin dış yanında sinir baskısı:</strong> uzun süre bacak bacak üstüne atma, çömelme, diz çökme, dizin altına oturan alçı, uzun yatış</li>
          <li><strong>Yaralanma ve ameliyat:</strong> diz çıkığı, baldır kemiği kırığı, kalça ya da diz protezi</li>
          <li><strong>Belden çıkan sinir:</strong> <a href="bel-fitigi.html">bel fıtığı</a></li>
          <li><strong>Yaygın sinir hasarı:</strong> <a href="diyabetik-noropati.html">diyabet</a>, kalıtsal sinir hastalıkları</li>
          <li><strong>Beyin ve omurilik:</strong> <a href="inme-rehabilitasyonu.html">inme</a>, <a href="multipl-skleroz.html">multipl skleroz</a>, <a href="boyunda-omurilik-basisi.html">omurilik basısı</a></li>
        </ul>
      </div>
    </div>
  </section>

  <section id="tani">
    <div class="wrap">
      <h2>Tanı nasıl konur?</h2>
      <p class="soft">Hekiminiz yürüyüşünüze, bacak ve ayak kaslarınızın gücüne ve his kaybının yerine bakar. Nedene göre röntgen, ultrason, MR ya da tomografi istenebilir. Sinir iletim testi ve EMG, sinirin nerede ve ne kadar etkilendiğini göstermeye yardım eder.</p>
      <p class="soft">İtalya'da 11 merkezde bu siniri etkilenen 69 kişinin alındığı, 49'unun izlendiği bir çalışmada güç, sinir ölçümleri ve günlük işlev zamanla belirgin biçimde düzeldi. Başlangıçta ayağı kaldıran kası daha güçlü olanların gidişi daha iyiydi.</p>
    </div>
  </section>

  <section id="tedavi">
    <div class="wrap">
      <p class="eyebrow">Tedavi</p>
      <h2>Neler yapılabilir?</h2>
      <div class="kinds">
        <div class="kind"><h3>Baskıyı kaldırmak</h3><dl><dt>İlk adım</dt><dd>Bacak bacak üstüne atmayın, uzun süre çömelmeyin. Yatarken dizin dış yanını sert yüzeyden koruyun.</dd></dl></div>
        <div class="kind"><h3>Ayak bileği ortezi (AFO)</h3><dl><dt>Ne işe yarar?</dt><dd>Ayağın düşmesini engeller, takılmayı azaltır. Ayağınızda his kaybı varsa ortezin vurduğu yerleri her gün kontrol edin.</dd></dl></div>
        <div class="kind"><h3>Fizyoterapi</h3><dl><dt>İçerik</dt><dd>Zayıf kasları güçlendirme, baldırı germe, yürüme ve denge çalışması. En iyi programı gösteren araştırma henüz yetersiz.</dd></dl></div>
        <div class="kind"><h3>Elektrik uyarımı</h3><dl><dt>Kimlere?</dt><dd>Özellikle inme ya da multipl skleroza bağlı düşük ayakta, yürürken ayağı kaldırmaya yardım edebilir.</dd></dl></div>
        <div class="kind"><h3>Ameliyat</h3><dl><dt>Ne zaman?</dt><dd>Sinir kesildiyse, üzerine kitle bastıysa ya da ameliyatsız tedaviye karşın düzelme yoksa sinir ameliyatı; kalıcı durumlarda tendon aktarımı ya da eklem dondurma düşünülebilir.</dd></dl></div>
      </div>
    </div>
  </section>

  <section id="dusme">
    <div class="wrap">
      <h2>Takılıp düşmemek için</h2>
      <ul class="dots">
        <li>Ayağı iyi saran, destekli ayakkabı giyin; evde terlikle dolaşmayın</li>
        <li>Halı ve kabloları toplayın, yürüdüğünüz yolu aydınlatın</li>
        <li>Merdivende trabzan kullanın, ilk ve son basamağı parlak bantla işaretleyin</li>
        <li>Gerekiyorsa baston kullanın</li>
      </ul>
      <p class="soft"><a href="ev-guvenligi.html">Ev güvenliği listesi</a> ile odaları tek tek gözden geçirebilirsiniz.</p>
    </div>
  </section>

  <section id="egzersizler">
    <div class="wrap">
      <p class="eyebrow">Evde egzersiz</p>
      <h2>Ayağı kaldıran kas ve baldır için dört egzersiz</h2>
      <p class="soft">Hareketler ve sayılar NHS Tayside'ın multipl sklerozlu kişiler için hazırladığı sayfadan alındı. Neden bulunmadan başlamayın; ameliyat, kırık ya da alçı sonrasıysa cerrahınızın iznini bekleyin. Germeleri ağrıya zorlamadan yapın. Güçsüzlük artıyorsa bırakıp hekiminize başvurun.</p>
      {ex_grid(["dz_up", "dz_res", "dz_calf", "dz_towel"], "ex four")}
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(DZ_FAQ)}
    </div>
  </section>

  <section id="uyari">
    <div class="wrap">
      <h2>Ne zaman hekime başvurmalı?</h2>
      <p class="soft"><strong>Hemen acil servise gidin; inme belirtisinde 112'yi arayın:</strong></p>
      <ul class="dots redflags">
        <li>Bacağınızda ya da vücudunuzun bir yarısında aniden güçsüzlük başladıysa, özellikle yüzde kayma, kolda güçsüzlük ya da konuşma bozukluğu varsa (inme olabilir; 112'yi arayın)</li>
        <li>İdrar yapamıyor, idrar ya da dışkınızı tutamıyorsanız veya makat ve cinsel organ çevreniz uyuştuysa</li>
        <li>Bel ağrısıyla birlikte bir ya da iki bacağınızda his kaybı geliştiyse ya da bacağınızdaki güçsüzlük saatler veya günler içinde artıyorsa</li>
        <li>Kaza, darbe, ameliyat ya da alçıdan sonra baldırınız çok gerginse, ağrı giderek dayanılmaz oluyorsa ya da ayağınız soğuk, soluk veya morsa</li>
      </ul>
      <p class="soft"><strong>Beklemeden bir hekime başvurun:</strong></p>
      <ul class="dots redflags">
        <li>Düşük ayak yeni başladıysa, ağrı olmasa bile</li>
        <li>Bacağınız alçıdayken fark ettiyseniz: aynı gün alçıyı yapan ekibe, ulaşamazsanız acil servise başvurun</li>
        <li>Diz ya da kalça ameliyatından sonra fark ettiyseniz: aynı gün ameliyat ekibinizi arayın</li>
        <li>İki ayağınızda birden varsa ya da giderek artıyorsa</li>
      </ul>
      {CTA_CARD("Nedeni araştırılmış düşük ayakta güçlendirme ve yürüme çalışması", "düşük ayak")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(DZ_SRC)}
    </div>
  </section>
</main>'''

page("dusuk-ayak.html", "Düşük Ayak",
     "Yürürken ayak ucu takılıyorsa: düşük ayak neden olur, bel fıtığı mı dizdeki sinir mi, ortez ne işe yarar? Dört egzersiz, düşmeyi önleme ve acil işaretler.",
     "dusuk-ayak.html", NECK_CSS, DZ_BODY, "",
     seo_title="Düşük Ayak: Nedenleri, Tedavisi ve Egzersizler | İhsan Eren",
     condition="Düşük ayak", faq_items=DZ_FAQ)
