# -*- coding: utf-8 -*-
# ASTIMDA EGZERSİZ VE NEFES (Rehabilitasyon rehberi; 15 Aralık 2026). Kullanıcı seçimi; KOAH rehberinin kardeşi.
# İlaç kararları hekime bırakıldı; doz yazılmadı. Kaynaklar: GINA 2026, ATS 2013, Cochrane 2020 ve 2013, Hansen 2020, Bruton 2018, NHS, Asthma + Lung UK, ALA.

_ex2("as_plb", "plb", "Büzük dudak nefesi", "Burnunuzdan nefes alın. Mum üfler gibi büzdüğünüz dudaklarınızdan, aldığınız sürenin en az iki katı kadar sürede yavaşça verin. Akciğerlerinizi zorla boşaltmaya çalışmayın. İlk denemeleri nefesiniz rahatken yapın.", "Günde 5–10 dakika")
_ex2("as_dia", "ly_breath", "Burundan, yavaş ve sakin nefes", "Rahat oturun, omuzlarınızı gevşetin. Burnunuzdan sakin bir nefes alın; göğsünüz değil, daha çok karnınız yükselsin. Acele etmeden verin. Başınız dönerse normal nefesinize dönün.", "Günde birkaç kez, birkaç dakika")
_ex2("as_warm", "walk", "Isınma yürüyüşü", "Egzersize kolay tempoda başlayın, hızınızı yavaş yavaş artırın. Aralara kısa süreli daha hızlı bölümler koyabilirsiniz.", "Egzersizden önce 10–15 dakika")
_ex2("as_sts", "sts", "Sandalyeden kalkıp oturma", "Sağlam bir sandalyenin önüne oturun. Nefes verirken ayağa kalkın, yavaşça oturun. Gerekirse ellerinizden destek alın.", "8–12 tekrar, 1–2 set, haftada 2–3 gün")
_ex2("as_push", "sk_push", "Duvar şınavı", "Ellerinizi omuz hizasında duvara koyun. Dirseklerinizi bükerek duvara yaklaşın, nefes verirken itin. Nefesinizi tutmayın.", "8–12 tekrar, 1–2 set, haftada 2–3 gün")
_ex2("as_row", "row", "Lastik bantla kürek çekme", "Bandı göğüs hizasında sağlam bir yere bağlayın. Dirseklerinizi geriye çekip kürek kemiklerinizi birbirine yaklaştırın, yavaşça bırakın.", "8–12 tekrar, 1–2 set, haftada 2–3 gün")

AS_FAQ = [
    ("Astımım var, spor yapabilir miyim?", "Evet. Uluslararası astım kılavuzu GINA, genel sağlık yararı için düzenli hareketi öneriyor ve egzersizin kaçınılması gereken bir tetikleyici olmadığını belirtiyor. Egzersiz belirtilerinizi artırıyorsa bırakmak yerine hekiminizle görüşün; bu, astımınızın yeterince kontrol altında olmadığını gösterebilir."),
    ("Egzersizden önce ilacımı kullanmalı mıyım?", "Bu kişiye göre değişir ve hekiminizin kararıdır. Yazılı bir astım eylem planınız varsa egzersiz için ne yapacağınız orada yazmalıdır. Kurtarıcı ilacınızı egzersiz sırasında yanınızda bulundurun."),
    ("Nefes egzersizleri astımı iyileştirir mi?", "Hayır, ilaç tedavisinin yerini tutmaz. 2020 tarihli Cochrane derlemesinde nefes egzersizleri üç ay sonra yaşam kalitesini artırdı; ancak ortalama fark, hastanın belirgin olarak hissedeceği kabul edilen eşiğin biraz altındaydı ve astım belirtilerinde belirgin bir yarar gösterilemedi. GINA'ya göre akciğer işlevini düzeltmez ve atak riskini azaltmaz."),
    ("Buteyko ya da Papworth yöntemi diğerlerinden üstün mü?", "Bunu gösteren yeterli kanıt yok; Cochrane derlemesindeki 22 çalışmadan yalnızca ikisi Buteyko'yu (biri pranayamayla birlikte), biri Papworth yöntemini incelemişti. Size iyi gelen, sakin ve rahat bir yöntemi seçebilirsiniz."),
    ("Soğukta koşunca öksürüyorum; ne yapabilirim?", "Soğuk ve kuru hava hava yollarını daraltabilir. Isınmayı uzatabilir, ağzınızı ve burnunuzu atkı ya da maskeyle örtebilir, çok soğuk günlerde içeride çalışabilirsiniz. Yakınmalar sürüyorsa hekiminize başvurun."),
    ("Yüzme astım için daha mı iyi?", "GINA 2026'ya göre yüzme iyi tolere edilir ve gençlerde akciğer işlevini artırabilir. Ancak kapalı havuzdaki klor bazı kişilerde belirtileri artırabilir. Size iyi gelen ve sürdürebileceğiniz hareket en iyi seçimdir."),
]

AS_SRC = [
    "Global Initiative for Asthma (GINA). " + ext("https://ginasthma.org/wp-content/uploads/2026/05/GINA-2026-Strategy-Report-WMS.pdf", "Global strategy for asthma management and prevention") + ". 2026.",
    "Global Initiative for Asthma (GINA). " + ext("https://ginasthma.org/wp-content/uploads/2026/07/GINA-Summary-Guide-2026-WEB-WMS.pdf", "Summary guide for asthma management and prevention") + ". 2026.",
    "American Thoracic Society. " + ext("https://THORACIC.ORG/statements/resources/allergy-asthma/exercise-induced-bronchoconstriction.pdf", "An official ATS clinical practice guideline: exercise-induced bronchoconstriction") + ". Am J Respir Crit Care Med. 2013;187(9):1016–1027.",
    "Santino TA, Chaves GSS, Freitas DA, Fregonezi GAF, Mendonça KMPP. " + ext("https://www.cochrane.org/CD001277/AIRWAYS_breathing-exercises-adults-asthma", "Breathing exercises for adults with asthma") + ". Cochrane Database Syst Rev. 2020;(3):CD001277.",
    "Carson KV, et al. " + ext("https://www.cochrane.org/evidence/CD001116_physical-training-asthma", "Physical training for asthma") + ". Cochrane Database Syst Rev. 2013;CD001116.",
    "Hansen ESH, et al. " + ext("https://www.doi.org/10.1183/13993003.00146-2020", "Effect of aerobic exercise training on asthma in adults: a systematic review and meta-analysis") + ". Eur Respir J. 2020.",
    "Bruton A, Lee A, Yardley L, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC5757422", "Physiotherapy breathing retraining for asthma: a randomised controlled trial") + ". Lancet Respir Med. 2018;6(1):19–28.",
    "Dogra S, Patlan I, O'Neill C, Lewthwaite H. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC7084595", "Recommendations for 24-hour movement behaviours in adults with asthma: a review of current guidelines") + ". Int J Environ Res Public Health. 2020;17(5):1789.",
    "Exercise is Medicine / American College of Sports Medicine. " + ext("https://acsm.org/wp-content/uploads/EIM_Being-Active-When-You-Have-Asthma_Flyer_English.pdf", "Being active when you have asthma") + ". 2024.",
    "Asthma + Lung UK. " + ext("https://asthmaandlung.org.uk/conditions/asthma/asthma-triggers/when-exercise-triggers-your-asthma", "When exercise triggers your asthma") + ". 30 Eylül 2024. " + ext("https://asthmaandlung.org.uk/living-with/cold-weather", "Cold weather") + ". 19 Kasım 2024.",
    "American Lung Association. " + ext("https://www.lung.org/lung-health-diseases/lung-health-wellness/breathing-exercises", "Breathing exercises") + ". 22 Haziran 2026.",
    "East Sussex Healthcare NHS Trust / Asthma + Lung UK. " + ext("https://www.esht.nhs.uk/wp-content/uploads/2026/04/My-keep-active-handbook.pdf", "Keep active handbook") + ".",
    "MedlinePlus. " + ext("https://medlineplus.gov/ency/patientinstructions/000053.htm", "How to breathe when you are short of breath") + ".",
    "NHS. " + ext("https://www.nhs.uk/conditions/asthma/asthma-attack", "Asthma attacks") + ". 7 Nisan 2025.",
    "St John Ambulance. " + ext("https://www.sja.org.uk/first-aid-advice/asthma-attack/", "Asthma attack") + ". 28 Nisan 2025.",
]

AS_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Rehabilitasyon rehberi</p>
    <h1>Astımda egzersiz ve nefes</h1>
    <p class="lede">Nefesi daralan birinin hareketten çekinmesi çok doğal. Oysa astım kontrol altındayken egzersiz hem mümkündür hem de önerilir. Bu rehber nasıl güvenle başlayabileceğinizi, ısınmanın neden önemli olduğunu, nefes egzersizlerinin neyi iyileştirip neyi iyileştirmediğini ve atakta ne yapılacağını anlatıyor. Egzersiz, ilaç tedavinizin yanında yer alır; onun yerine geçmez.</p>
    <p class="meta">Son güncelleme: 15 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>10–15 dk</b><span>Egzersizden önce ısınma; hava yollarının daralmasını azaltabilir</span></div>
        <div class="stat"><b>150 dk</b><span>Haftalık orta tempolu hareket hedefi; genel nüfus için önerilen miktar astımda da kullanılıyor</span></div>
        <div class="stat"><b>Durun</b><span>Öksürük, hırıltı ya da göğüste sıkışma başlarsa eylem planınızı uygulayın</span></div>
        <div class="stat"><b>112</b><span>Konuşmakta zorlanma, dudakta morarma ya da ilaçla geçmeyen darlıkta hemen arayın</span></div>
      </div>
      <div class="note warn" style="margin-top:22px"><strong>Astım atağında egzersiz ya da nefes tekniği denemeyin.</strong> Dik oturun, sakin kalmaya çalışın ve kurtarıcı ilacınızı eylem planınızda yazdığı gibi kullanın. Yazılı planınız yoksa ve ilacınızla hızla rahatlamıyorsanız beklemeyin. İlacınız yanınızda değilse, kötüleşiyorsanız, plandaki en yüksek miktara karşın düzelmiyorsanız ya da konuşmakta zorlanıyorsanız 112'yi arayın.</div>
    </div>
  </section>

  <section id="neden">
    <div class="wrap two">
      <div>
        <h2>Egzersiz neden nefesi daraltabilir?</h2>
        <p class="soft">Hızlı solurken içeri daha çok soğuk ve kuru hava girer; hassas hava yolları geçici olarak daralabilir. Öksürük, hırıltı ve göğüste sıkışma çoğunlukla egzersiz bittikten sonra artar ve genellikle 30–90 dakikada düzelir. Ama geçmesini beklemeyin: durun, eylem planınızı uygulayın; düzelmiyor ya da kötüleşiyorsanız 112'yi arayın. Egzersizde kondisyon eksikliğine bağlı nefeslenme ise durunca hafifler.</p>
        <p class="soft">Belirtiler sık geliyorsa bu, astımın yeterince kontrol altında olmadığını gösterebilir. Çözüm hareketi bırakmak değil, tedaviyi hekiminizle gözden geçirmektir.</p>
      </div>
      <div>
        <h2>Egzersiz ne kazandırır?</h2>
        <ul class="dots">
          <li><b>Kondisyon artar:</b> 21 çalışmalık Cochrane derlemesinde (2013) egzersiz dayanıklılığı artırdı; çalışmalarda astım belirtilerinin kötüleştiği bildirilmedi.</li>
          <li><b>Astım kontrolü biraz düzelebilir:</b> 543 yetişkinle yapılmış 11 çalışmanın derlemesinde (2020) aerobik egzersiz kontrolü ölçülü biçimde iyileştirdi, hava yolu iltihabını değiştirmedi.</li>
          <li><b>Akciğer işlevi pek değişmez:</b> 2020 derlemesinde küçük ve kesin olmayan bir düzelme görüldü. GINA 2026, hareketi akciğeri “açmak” için değil, genel sağlık yararı için öneriyor.</li>
        </ul>
      </div>
    </div>
  </section>

  <section id="baslamak">
    <div class="wrap">
      <h2>Güvenle başlamak için</h2>
      <ul class="tx">
        <li><b>Önce kontrol</b><span>Belirtileriniz varken başlamayın. Egzersiz belirtilerinizi tetikliyorsa güvenli planı hekiminizle konuşun.</span></li>
        <li><b>İlacınız yanınızda</b><span>Kurtarıcı ilacınızı her zaman yanınızda taşıyın. Egzersizden önce ilaç gerekip gerekmediğine hekiminiz karar verir.</span></li>
        <li><b>Uzun ısınma</b><span>10–15 dakika, kolaydan ortaya doğru; sonunda yavaşlayarak bitirin. ABD göğüs hastalıkları kılavuzu egzersizden önce ısınmayı güçlü biçimde öneriyor.</span></li>
        <li><b>Konuşma testi</b><span>Orta tempoda, arada bir iki kez nefes alarak konuşabilirsiniz. Cümle kuramıyorsanız yavaşlayın.</span></li>
        <li><b>Hava koşulları</b><span>Çok soğuk, kuru ya da kirli havada yorucu egzersizi içeriye alabilirsiniz. Soğukta ağzınızı ve burnunuzu atkıyla gevşekçe örtmek yardımcı olabilir.</span></li>
        <li><b>Durma işareti</b><span>Öksürük, hırıltı ya da göğüste sıkışma başlarsa durun ve eylem planınızı uygulayın.</span></li>
      </ul>
    </div>
  </section>

  <section id="nefes">
    <div class="wrap">
      <p class="eyebrow">Bilim ne diyor?</p>
      <h2>Nefes egzersizleri neyi iyileştirir?</h2>
      <div class="kinds">
        <div class="kind"><h3>Yaşam kalitesi</h3><dl><dt>Biraz artabilir</dt><dd>22 çalışma ve 2.880 yetişkini kapsayan Cochrane derlemesinde (2020) üç ayda yaşam kalitesi arttı; fark küçüktü. 655 kişilik bir İngiltere çalışmasında fizyoterapistin öğrettiği nefes eğitimi, videolu ev programıyla benzer bir iyileşme sağladı.</dd></dl></div>
        <div class="kind"><h3>Belirtiler</h3><dl><dt>Yarar gösterilemedi</dt><dd>Aynı derlemede astım belirtilerinde belirgin bir yarar gösterilemedi; bu konudaki kanıt sınırlı.</dd></dl></div>
        <div class="kind"><h3>Akciğer ve ataklar</h3><dl><dt>Değişmez</dt><dd>GINA 2026'ya göre akciğer işlevini düzeltmez ve atak riskini azaltmaz. Yararın bir bölümü gevşemeden ve kişinin kendi bakımına katılmasından gelebilir.</dd></dl></div>
      </div>
    </div>
  </section>

  <section id="egzersizler">
    <div class="wrap">
      <p class="eyebrow">Evde program</p>
      <h2>İki nefes, bir ısınma, üç güç hareketi</h2>
      <p class="soft">Nefes hareketlerini rahatken çalışın; atağı durdurmak için kullanmayın. Güç hareketlerinin tekrar sayıları genel önerilerdir. Aerobik hareketi haftada 3–5 güne yayıp 150 dakikaya yavaş yavaş ulaşabilirsiniz; yeni başlıyorsanız birkaç dakikalık yürüyüşlerle başlayabilirsiniz.</p>
      {ex_grid(["as_plb", "as_dia", "as_warm", "as_sts", "as_push", "as_row"])}
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(AS_FAQ)}
      <p class="soft" style="margin-top:18px">KOAH'ınız varsa <a href="koah.html">KOAH ve nefes darlığı</a>, soğukta hareket için <a href="kisin-hareket.html">kışın güvenle hareket</a>, haftalık hedef için <a href="hareket.html">ne kadar hareket yeterli</a> rehberine bakabilirsiniz.</p>
    </div>
  </section>

  <section id="uyari">
    <div class="wrap">
      <h2>Ne zaman hemen yardım istemeli?</h2>
      <p class="soft"><strong>Hemen 112'yi arayın:</strong></p>
      <ul class="dots redflags">
        <li>Nefes darlığı yüzünden cümle kuramamak ya da konuşamamak</li>
        <li>Dudaklarda, kulak memelerinde ya da tırnaklarda gri-mavi renk</li>
        <li>Kurtarıcı ilaca karşın düzelmemek, kötüleşmek ya da ilacın yanınızda olmaması</li>
        <li>Uykuya eğilim, bilinç bulanıklığı ya da tükenme</li>
        <li>Göğüs ağrısı ya da bayılma</li>
        <li>İlk kez astım atağına benzer bir nefes darlığı yaşamak</li>
      </ul>
      <p class="soft">Hastaneye kendiniz araç kullanarak gitmeyin.</p>
      <p class="soft"><strong>Beklemeden hekiminize başvurun:</strong></p>
      <ul class="dots redflags">
        <li>Hastaneye gitmeden geçen bir ataktan sonra, 2 gün içinde</li>
        <li>Kurtarıcı ilaca daha sık gerek duyuyorsanız ya da geceleri belirtilerle uyanıyorsanız</li>
        <li>Egzersizde belirtiler yeni başladıysa ya da giderek artıyorsa</li>
      </ul>
      {CTA_CARD("Astımda egzersiz ve nefes eğitimi", "astımda egzersiz ve nefes eğitimi")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(AS_SRC)}
    </div>
  </section>
</main>'''

page("astim-egzersiz.html", "Astımda Egzersiz ve Nefes",
     "Astımı olanlar için güvenli egzersiz: ısınma, soğuk hava, nefes egzersizlerinin gerçek yararı, evde altı uygulama ve atakta ne yapılacağı.",
     "astim-egzersiz.html", NECK_CSS, AS_BODY, "",
     seo_title="Astımda Egzersiz ve Nefes Egzersizleri: Güvenli Başlangıç | İhsan Eren",
     condition="Astım", faq_items=AS_FAQ)
