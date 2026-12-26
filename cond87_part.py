# -*- coding: utf-8 -*-
# DÜŞÜK EL (radial sinir felci; Hastalık rehberi, bölge: omuz = kol ve el; 26 Aralık 2026). Egzersizler: CUH pasif el bileği broşürü (Şubat 2024).
def _de(v, dur="5s"): return anim_t(v, dur=dur, typ="rotate")
_OTH = '<path class="fig" d="M{a}"/>'
SV["de_ext"] = fig(TABLE + '<path class="fig" d="M14 64 H62"/>'
    f'<g>{_de("38 62 64;-38 62 64;38 62 64")}<path class="fig hl" d="M62 64 H86"/><path class="fig" d="M80 70 L98 88"/><circle cx="80" cy="70" r="4.5" fill="#2A6F6B"/></g>',
    "Bileği yukarı kaldırma")
SV["de_fing"] = fig(TABLE + '<path class="fig" d="M8 64 H74"/>'
    f'<path class="fig hl" d="M74 64 L88 72 L84 86">{anim_d("M74 64 L88 72 L84 86;M74 64 L90 62 L106 60;M74 64 L88 72 L84 86", dur="5s")}</path>'
    f'<path class="fig" d="M112 104 L88 90">{anim_d("M112 104 L88 90;M114 88 L104 66;M112 104 L88 90", dur="5s")}</path>',
    "Parmakları düzeltme")
SV["de_grav"] = fig(
    '<path class="obj" d="M12 96 H108"/><path class="fig" d="M20 60 H62"/>'
    f'<g>{_de("30 62 60;-22 62 60;30 62 60")}<path class="fig hl" d="M62 60 H92"/><path class="fig hl" d="M72 60 L80 70"/></g>'
    '<path d="M98 78 A40 40 0 0 0 100 42 M94 46 L100 42 L105 47" fill="none" stroke="#C8963E" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="4 4"/>',
    "Yan duruşta bilek açma (üstten)")
EXT["de_ext"] = ("Bileği yukarı kaldırma (yardımla)", "Ön kolunuzu masaya koyun, eliniz kenardan taşsın. Sağlam elinizle avucunuzdan destekleyip bileğinizi yavaşça yukarı kaldırın ve bekleyin. Sonra elinizi bırakmadan, destekleyerek yavaşça düze getirin.", "5 saniye tutun, 5–10 tekrar, günde 4–5 kez")
_ex2("de_thumb", "thumb", "Başparmağı açma (yardımla)", "Eliniz masada desteklenirken sağlam elinizle başparmağınızı kökünden tutun ve avucunuzdan uzağa doğru nazikçe açın. Bekleyin, sonra yavaşça geri getirin.", "5 saniye tutun, 5–10 tekrar, günde 4–5 kez")
EXT["de_fing"] = ("Parmakları düzeltme (yardımla)", "Ön kolunuz ve bileğiniz masada desteklenirken sağlam elinizle parmaklarınızı ve başparmağınızı nazikçe düzeltin. Zorlamadan bekleyin ve bırakın.", "5 saniye tutun, 5–10 tekrar, günde 4–5 kez")
EXT["de_grav"] = ("Yan duruşta bilek açma", "Serçe parmağınız altta, başparmağınız üstte kalacak biçimde elinizi masaya koyun. Elinizi masadan kaldırmadan, bileğinizi elinizin sırtı yönünde açmaya çalışın. Bu duruşta yerçekimi zorlaştırmaz; küçük bir kıpırtı bile iyileşmenin izidir.", "Yorulmadan 5–10 deneme, gün içinde birkaç kez")

DE_FAQ = [
    ("Uyandım, elim düşmüştü. İnme mi geçirdim?", "Emin olamazsınız; bu yüzden beklemeden acil serviste değerlendirilmelidir. Yüzde kayma, konuşma bozukluğu, kolun tamamında ya da bacakta güçsüzlük varsa hemen 112'yi arayın. Radial sinir baskısında yüz ve bacak etkilenmez, avuç içi hissi korunur ve bilek desteklendiğinde yumruk yapılabilir; ama ayrımı evde kendiniz yapmaya çalışmayın."),
    ("Ne kadar sürede düzelir?", "Baskıya bağlı olanlar çoğunlukla haftalar ya da birkaç ay içinde düzelir. StatPearls derlemesi, radial sinir felçlerinin %90'ından fazlasının yalnızca izlemle 3–4 ayda geçtiğini bildiriyor. Kol kemiği kırığına eşlik edenlerde iyileşme bir yılı bulabilir."),
    ("Atel takmam şart mı?", "Çoğu kişide önerilir. Bileği hafif yukarıda tutan atel, elinizi kullanmanızı kolaylaştırır ve bileğin sürekli düşük kalmasını önler. Hangi atelin, günde ne kadar takılacağını hekiminiz ya da el terapistiniz belirler."),
    ("Avucumu sıkamıyorum, başka bir sinir de mi etkilendi?", "Her zaman değil. Bilek düşükken parmakları büken kaslar kısalmış durumda kalır ve kavrama zayıflar. Bileğinizi düz tuttuğunuzda kavramanız belirgin güçleniyorsa bu beklenen bir bulgudur. Yine de hekiminize söyleyin."),
    ("Ne zaman ameliyat gerekir?", "Sinir kesildiyse ya da sıkıştıran bir oluşum varsa erken düşünülür. Diğer durumlarda önce beklenir; aylar geçtiği hâlde iyileşme izi yoksa sinir ameliyatı ya da tendon aktarımı değerlendirilir."),
]

DE_SRC = [
    ext("https://www.ncbi.nlm.nih.gov/books/NBK537304/", "Radial nerve injury") + ". StatPearls. 2026.",
    "Hendrickx LAM, Hilgersom NFJ, Alkaduhimi H, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC7966639", "Radial nerve palsy associated with closed humeral shaft fractures: a systematic review of 1758 patients") + ". Arch Orthop Trauma Surg. 2021;141(4):561–568.",
    "WebMD Ignite. " + ext("https://healthy.kaiserpermanente.org/health-wellness/health-encyclopedia/he.radial-nerve-palsy-care-instructions.abq5239", "Radial nerve palsy: care instructions") + ". 3 Ekim 2026.",
    "Cambridge University Hospitals NHS Foundation Trust. " + ext("https://www.cuh.nhs.uk/patient-information/hand-therapy-passive-wrist-exercises/", "Hand therapy passive wrist exercises") + ". 16 Şubat 2024.",
]

DE_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Hastalık rehberi</p>
    <h1>Düşük el: bileği ve parmakları kaldıramamak</h1>
    <p class="lede">Eliniz bilekten sarkıyor, bileğinizi ve parmaklarınızı yukarı kaldıramıyor musunuz? Kolun arkasından dolanan radial sinir etkilenmiş olabilir. Çoğu zaman uykuda kolun üzerine yatmak gibi bir baskıdan sonra ya da kol kemiği kırığıyla birlikte görülür ve çoğunlukla düzelir. Ama önce inme olmadığından emin olunmalıdır.</p>
    <p class="meta">Son güncelleme: 26 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="callout"><p><strong>Önce bunu kontrol edin:</strong> el ya da kol güçsüzlüğü aniden başladıysa ya da uyandığınızda fark ettiyseniz, başka belirti olmasa bile beklemeden acil servise gidin. Yüzde kayma, konuşma bozukluğu, kolun tamamında ya da bacakta güçsüzlükten biri bile varsa 112'yi arayın. İnmede dakikalar önemlidir.</p></div>
      <div class="stats" style="margin-top:20px">
        <div class="stat"><b>%90'dan fazla</b><span>Radial sinir felçlerinde yalnızca izlemle düzelme oranı</span></div>
        <div class="stat"><b>3–4 ay</b><span>Bu iyileşmenin genellikle sürdüğü zaman</span></div>
        <div class="stat"><b>10'da 1</b><span>Kapalı kol kemiği gövde kırıklarında radial sinirin baştan etkilenme oranı</span></div>
        <div class="stat"><b>%94</b><span>Kırığa eşlik edenlerde yeni bir girişim gerekmeden düzelme (derleme, 40 çalışma)</span></div>
      </div>
    </div>
  </section>

  <section id="nedir">
    <div class="wrap two">
      <div>
        <h2>Nasıl fark edilir?</h2>
        <ul class="dots">
          <li>Avuç yere bakarken el bilekten sarkar</li>
          <li>Bilek, parmak kökleri ve başparmak yukarı kaldırılamaz</li>
          <li>El sırtında, başparmak ile işaret parmağı arasında uyuşma</li>
          <li>Bilek düşük olduğu için kavrama zayıf gelir</li>
        </ul>
        <p class="soft">Sinir koltuk altında sıkıştıysa dirseği düzeltmek de zorlaşır. Dirsek altında etkilendiyse yalnızca parmaklar düşebilir ve uyuşma olmayabilir.</p>
      </div>
      <div>
        <h2>Neden olur?</h2>
        <ul class="dots">
          <li>Kolun sandalye arkalığına ya da sert bir yüzeye dayalı kalması; özellikle alkol ya da uyku ilacından sonra derin uykuda</li>
          <li>Kol kemiği kırığı ya da ameliyatı</li>
          <li>Koltuk değneğine koltuk altından yüklenmek</li>
          <li>Sıkı alçı, sargı ya da bant</li>
          <li>Tekrarlı ve zorlayıcı kol kullanımı</li>
        </ul>
      </div>
    </div>
  </section>

  <section id="tani">
    <div class="wrap">
      <h2>Tanı nasıl konur?</h2>
      <p class="soft">Hekiminiz bilek, parmak ve dirsek gücünüze ve his kaybının yerine bakar. Böylece sorunun boyunda mı, kolda mı, yoksa beyinde mi olduğu ayrılır. Yaralanma varsa röntgen; gerekirse ultrason, MR, sinir iletim testi ve EMG istenir. EMG sinirin iyileşmesini izlemek için de kullanılır.</p>
    </div>
  </section>

  <section id="tedavi">
    <div class="wrap">
      <p class="eyebrow">Tedavi</p>
      <h2>Beklerken elinizi korumak</h2>
      <div class="kinds">
        <div class="kind"><h3>Baskıyı kaldırmak</h3><dl><dt>İlk adım</dt><dd>Kolunuzu sert kenarlara dayamayın, üzerine yatmayın. Koltuk değneğinde yükü koltuk altınıza değil ellerinize verin.</dd></dl></div>
        <div class="kind"><h3>Atel</h3><dl><dt>Ne işe yarar?</dt><dd>Bileği hafif yukarıda tutar, kavramayı kolaylaştırır. Güç geri geldikçe takma süresi azaltılır.</dd></dl></div>
        <div class="kind"><h3>Hareketi korumak</h3><dl><dt>Neden?</dt><dd>Kaslar uyanana kadar eklemlerin tutuk kalmaması için sağlam elle yardımlı hareket yapılır.</dd></dl></div>
        <div class="kind"><h3>Deriyi korumak</h3><dl><dt>Dikkat</dt><dd>Elinizin uyuşan bölümü sıcağı ve kesiği hissetmeyebilir. Ocak, ütü ve sıcak suda öbür elinizle kontrol edin; atelin vurduğu yerlere her gün bakın.</dd></dl></div>
        <div class="kind"><h3>Güçlendirme</h3><dl><dt>Ne zaman?</dt><dd>Kas kendiliğinden kıpırdamaya başlayınca, terapistinizin belirlediği yükle. İyileşme genellikle bilekten başlar, başparmak ve işaret parmağı en son döner.</dd></dl></div>
      </div>
    </div>
  </section>

  <section id="egzersizler">
    <div class="wrap">
      <p class="eyebrow">Evde egzersiz</p>
      <h2>Bileği ve parmakları esnek tutmak için dört hareket</h2>
      <p class="soft">Doz, bir NHS hastanesinin genel el bileği broşüründen uyarlandı; broşür radial sinir felcine özel değildir, hareketler yaygın el terapisi uygulamalarıdır. Başlamadan önce hekiminize ya da el terapistinize gösterin. Kırık, ameliyat ya da tendon onarımı varsa cerrahınız izin vermeden yapmayın. Gerilme olağandır; keskin ağrıda bırakın.</p>
      {ex_grid(["de_ext", "de_fing", "de_thumb", "de_grav"], "ex four")}
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(DE_FAQ)}
    </div>
  </section>

  <section id="uyari">
    <div class="wrap">
      <h2>Ne zaman hekime başvurmalı?</h2>
      <p class="soft"><strong>Hemen 112'yi arayın ya da acil servise gidin:</strong></p>
      <ul class="dots redflags">
        <li>Güçsüzlüğe yüzde kayma, konuşma bozukluğu, bacakta güçsüzlük ya da ani şiddetli baş ağrısı eşlik ediyorsa (112)</li>
        <li>El düşüklüğü aniden başladıysa ya da uyandığınızda fark ettiyseniz, ağrı ve başka belirti olmasa bile</li>
        <li>Düşme, darbe ya da kesikten sonra el düştüyse ya da kolda şekil bozukluğu varsa</li>
        <li>Alçı ya da sargıdan sonra ağrı dayanılmaz oluyor, parmaklar morarıyor, soğuyor ya da uyuşuyorsa</li>
      </ul>
      <p class="soft"><strong>Aynı gün hekime başvurun:</strong></p>
      <ul class="dots redflags">
        <li>Güçsüzlük günler içinde yavaş yavaş geliştiyse</li>
      </ul>
      <p class="soft"><strong>Kontrol tarihini beklemeden haber verin:</strong></p>
      <ul class="dots redflags">
        <li>Güçsüzlük ya da uyuşma artıyorsa veya öbür elinizde de başladıysa</li>
        <li>Üç ay geçtiği hâlde hiç kıpırtı yoksa</li>
      </ul>
      {CTA_CARD("Tanısı konmuş düşük elde hareket, atel uyumu ve güçlendirme", "düşük el (radial sinir)")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(DE_SRC)}
    </div>
  </section>
</main>'''

page("dusuk-el.html", "Düşük El",
     "Bileğinizi ve parmaklarınızı kaldıramıyorsanız: düşük el (radial sinir felci) neden olur, inmeden farkı, atel, iyileşme süresi, dört hareket ve acil işaretler.",
     "dusuk-el.html", NECK_CSS, DE_BODY, "",
     seo_title="Düşük El: Radial Sinir Felci ve İyileşme | İhsan Eren",
     condition="Radial sinir felci", faq_items=DE_FAQ)
