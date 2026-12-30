# -*- coding: utf-8 -*-
# Yeni rehber (27): piriformis sendromu. cond26_part.py'den sonra exec edilir. Video yok.
# slump, bridge, abd, sideplank, hext mevcut anahtarlar (çevirileri hazır); piriformis germe bu sayfaya özel.

_ex2("pi_str", "k2c", "Piriformis germe", "Sırtüstü yatın, dizleriniz bükülü olsun. Ağrılı tarafınızın ayak bileğini diğer dizinizin üzerine koyun (4 rakamı gibi). Alttaki uyluğunuzu iki elinizle tutup göğsünüze doğru yavaşça çekin; ağrılı kalçanızın arkasında hafif bir gerilme hissedin. Uyuşma ya da karıncalanma artarsa bırakın.", "30 saniye tutun, 3 tekrar")
# Üstten görünüş: ağrılı bacak (vurgulu) 4 rakamı gibi diğer dizin üzerinde; eller alttaki uyluğu göğse çeker.
def _pi4(k, d):  # k: göğse çekme miktarı
    return {"o": f"M67 62 L70 {88-k} L70 {106-k}", "h": f"M53 62 L30 {80-k} L74 {84-k}",
            "a": f"M47 32 L42 52 L64 {76-k}", "b": f"M73 32 L84 50 L75 {76-k}"}[d]
def _pi_p(d, cls): return f'<path class="{cls}" d="{_pi4(0, d)}">{anim_d(_pi4(0, d) + ";" + _pi4(14, d) + ";" + _pi4(0, d))}</path>'
SV["pi_str"] = fig('<rect x="20" y="3" width="80" height="114" rx="6" fill="none" stroke="#B9CBC6" stroke-width="2"/>'
    '<circle class="hd" cx="60" cy="16" r="7"/><path class="fig" d="M47 32 H73 M60 25 V62 M53 62 H67"/>'
    + _pi_p("o", "fig") + _pi_p("a", "fig") + _pi_p("b", "fig") + _pi_p("h", "fig hl"), "Piriformis germe, üstten görünüş")
_ex2("pi_abd", "abd", "Yan yatarak bacak kaldırma", "Yan yatın, alttaki dizinizi hafifçe bükün. Üstteki bacağınızı dizi düz, ayak ucu öne bakacak şekilde yukarı kaldırın ve yavaşça indirin.", "Her iki yana 10–15 tekrar")

PI_FAQ = [
 ("Siyatik ile piriformis sendromu aynı şey mi?", "Hayır. Siyatik, siyatik sinir boyunca bacağa yayılan ağrının adıdır ve en sık nedeni bel fıtığıdır. Piriformis sendromunda ise sinirin kalçadaki piriformis kası tarafından sıkıştırıldığı düşünülür; 2010’daki bir derlemenin yazarları ortopedi pratiğinde siyatik ağrılarının %1’inin ya da daha azının bu nedenle olduğunu tahmin ediyor, ancak tahminler çalışmadan çalışmaya değişiyor. Bel fıtığı için bel fıtığı rehberimize bakabilirsiniz."),
 ("Uzun oturmak kötüleştirir mi?", "Oturunca, özellikle sert bir sandalyede artan ağrı bu sendromun tipik özelliklerindendir. Siyatik ağrısında uzun süre oturmamak ya da yatmamak önerilir; uzun süre oturmanız gerekiyorsa ara ara kalkıp hareket edebilirsiniz."),
 ("Hangi test tanı koydurur?", "Tek başına tanı koyduran bir test yok. Muayenede kullanılan pek çok test tanımlanmış, ancak ne kadar doğru sonuç verdikleri konusunda henüz kesin bir sonuca varılamıyor. Tanı, belirtiler ve muayene bulguları birlikte değerlendirilerek ve bel kaynaklı nedenler de düşünülerek konur."),
 ("İğne ya da ameliyat gerekir mi?", "Çoğu zaman egzersiz ve etkinliği düzenlemekle başlanır. Zaman zaman kortizon iğnesi yardımcı olabilir; ameliyat ise çok nadiren gerekir."),
]

PI_SRC = [
 "Hopayian K, Song F, Riera R, Sambandan S. The clinical features of the piriformis syndrome: a systematic review. Eur Spine J. 2010;19(12):2095–2109. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC2997212", "PMC2997212") + ". Full report: " + ext("https://ueaeprints.uea.ac.uk/id/eprint/34961/1/PS_SR_Full_report.pdf", "ueaeprints.uea.ac.uk") + ".",
 "Hopayian K, Danielyan A. Four symptoms define the piriformis syndrome: an updated systematic review of its clinical features. Eur J Orthop Surg Traumatol. 2018;28(2):155–164. " + ext("https://ueaeprints.uea.ac.uk/id/eprint/92822", "ueaeprints.uea.ac.uk") + ".",
 "Martin HD, Reddy M, Gómez-Hoyos J. " + ext("https://doi.org/10.1093/jhps/hnv029", "Deep gluteal syndrome") + ". J Hip Preserv Surg. 2015;2(2):99–107.",
 "NHS Lothian. " + ext("https://policyonline.nhslothian.scot/wp-content/uploads/2025/02/Piriformis-Syndrome.pdf", "Piriformis syndrome") + ". January 2025.",
 "NHS. " + ext("https://www.nhs.uk/conditions/sciatica/", "Sciatica") + ". Page last reviewed 3 December 2024.",
]

PI_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Hastalık rehberi</p>
    <h1>Piriformis sendromu</h1>
    <p class="lede">Piriformis, kalçanın derininde, bacağı dışa döndüren bir kastır; siyatik sinir bu kasın yakınından, bazen de içinden geçer. Piriformis sendromunda sinirin bu kas tarafından sıkıştırıldığı düşünülür. Bu sendrom, kalçada oturunca artan ve bacağın arkasına yayılabilen bir ağrıyla kendini gösterir. Tartışmalı bir tanıdır; siyatik ağrısı çok daha sık olarak bel fıtığından kaynaklanır.</p>
    <p class="meta">Son güncelleme: 30 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>≤ %1</b><span>2010’daki derlemenin yazarlarına göre ortopedi pratiğinde siyatik ağrıları içindeki payı; tahminler çalışmadan çalışmaya değişiyor</span></div>
        <div class="stat"><b>4 bulgu</b><span>En sık bildirilenler: kalça ağrısı, oturunca artma, kalçada basınca hassasiyet, kası geren hareketlerle ağrı</span></div>
        <div class="stat"><b>55 çalışma</b><span>2010’daki sistematik derlemede incelendi; konudaki yayınların çoğu olgu serisi ve anlatı derlemesi</span></div>
        <div class="stat"><b>30 saniye</b><span>Germe egzersizlerinde önerilen bekleme süresi</span></div>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap two">
      <div>
        <h2>Belirtiler</h2>
        <ul class="dots">
          <li>Kalçada ağrı ve basınca hassasiyet.</li>
          <li>Oturunca, özellikle sert sandalyede artan ağrı.</li>
          <li>Uyluğun arkasında karıncalanma, uyuşma ya da yanma; bazen ayağa kadar.</li>
          <li>Kalçada, kasıkta ya da uyluğun arkasında künt ya da yanıcı ağrı.</li>
          <li>Bacakta ağırlık ya da yorgunluk hissi.</li>
        </ul>
      </div>
      <div>
        <h2>Neden olur?</h2>
        <ul class="dots">
          <li>Siyatik sinirin piriformis kası tarafından sıkıştırılması.</li>
          <li>Etkinliğin miktarında ya da şiddetinde ani artış.</li>
          <li>Bacaktaki başka bir yaralanmayı telafi etmeye çalışmak.</li>
        </ul>
        <p class="soft">Riski artıranlar:</p>
        <ul class="dots">
          <li>Koşu ve sıçrama sporları, uzun yürüyüş, merdiven ya da yokuş çıkmak.</li>
          <li>Kas gücünün ya da esnekliğin yetersiz olması.</li>
        </ul>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap two">
      <div>
        <h2>Tanı neden zor?</h2>
        <p class="soft">2010’da 55 çalışmayı inceleyen sistematik derlemeye göre bu konudaki yayınlar çoğunlukla olgu serilerinden ve anlatı türünde derlemelerden oluşuyor. En sık bildirilen dört bulgu kalça ağrısı, kalçada siyatik çentik üzerinde basınca hassasiyet, oturunca artan ağrı ve piriformis kasını geren hareketlerle ortaya çıkan ağrıydı.</p>
        <p class="soft">2018’deki güncel derlemeye göre eldeki çalışmalardan belirtilerin ve muayene testlerinin ne kadar doğru sonuç verdiği konusunda bir sonuca varılamıyor; düz bacak kaldırma testinde kısıtlılık olması bu tanıyı dışlamıyor; bu kısıtlılık, piriformis sendromu bildirilen hastalarda da sık görülen bulgular arasında.</p>
        <p class="soft">Siyatik sinir kalçanın derininde yalnızca piriformis kasıyla değil; başka kaslar, lifli bantlar ya da damarlarla da sıkışabilir. Bu yüzden 2015’teki bir derlemeye göre bu tablo bugün daha geniş bir adla, “derin gluteal sendrom” olarak ele alınıyor.</p>
      </div>
      <div>
        <h2>Ne kadar sık?</h2>
        <p class="soft">Kesin bilinmiyor. 2010’daki derlemenin yazarları, ortopedi pratiğinde siyatik ağrıları içinde piriformis sendromunun payını %1 ya da daha az olarak tahmin etti. Aynı derlemedeki hastane kaynaklı diğer tahminler farklı hasta gruplarına dayanıyor; %15’e varan daha yüksek tahminleri yazarlar güvenilir bulmuyor. Siyatik ağrısının en sık nedeni bel fıtığıdır; dar kanal ve bel kayması da siyatik yapabilir. Bu yüzden belden kaynaklanan nedenler de düşünülmelidir.</p>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap">
      <h2>Neler iyi gelir?</h2>
      <div class="kinds">
        <div class="kind"><span class="n">1</span><h3>Etkinliği düzenleyin</h3><p>Belirtileri artıran etkinliğe bir süre ara verebilirsiniz. Siyatik ağrısında uzun süre oturmamak ya da yatmamak da önerilir.</p></div>
        <div class="kind"><span class="n">2</span><h3>Germe ve güçlendirme</h3><p>Germe ve güçlendirme egzersizleri önerilir; germe egzersizlerinde her pozisyonu 30 saniye tutabilirsiniz.</p></div>
        <div class="kind"><span class="n">3</span><h3>Tenis topuyla masaj</h3><p>Kalça kaslarınıza tenis topuyla masaj yapabilirsiniz.</p></div>
        <div class="kind"><span class="n">4</span><h3>Buz, sıcak, ağrı kesici</h3><p>Düzenli aralıklarla 20 dakikalık buz uygulaması yangıyı (inflamasyonu) azaltmaya, sıcak uygulama esnekliği artırmaya yardımcı olabilir. Ağrı kesici kullanmanız gerekiyorsa hekiminize danışın.</p></div>
      </div>
      <p class="soft" style="margin-top:18px">Belden bacağa yayılan ağrı için <a href="bel-fitigi.html">bel fıtığı</a>, kalçanın dış yanındaki ağrı için <a href="kalca-yan-agrisi.html">kalça yan ağrısı</a> rehberine bakabilirsiniz.</p>
    </div>
  </section>

  <section id="egzersizler">
    <div class="wrap">
      <p class="eyebrow">Evde egzersiz</p>
      <h2>Kalçayı rahatlatan altı egzersiz</h2>
      <p class="soft">Hareketleri yavaş ve kontrollü yapın. Bacaktaki uyuşma ya da karıncalanma artarsa o hareketi bırakabilir, bir hekime ya da fizyoterapiste danışabilirsiniz. Tekrar sayıları ve süreler genel önerilerdir; germe egzersizlerindeki 30 saniye dışında bir kaynağa dayanmaz.</p>
      {ex_grid(["pi_str", "slump", "bridge", "pi_abd", "sideplank", "hext"])}
    </div>
  </section>

  <section>
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(PI_FAQ)}
    </div>
  </section>

  <section>
    <div class="wrap">
      <h2>Ne zaman hekime başvurmalı?</h2>
      <ul class="dots redflags">
        <li>Ağrı birkaç haftada düzelmiyor, kötüleşiyor ya da günlük işlerinizi engelliyorsa</li>
        <li>Acil servise başvurun: siyatik ağrısı iki bacakta birden varsa</li>
        <li>Acil servise başvurun: iki bacakta ciddi ya da giderek artan güçsüzlük veya uyuşma varsa</li>
        <li>Acil servise başvurun: cinsel organların ya da makatın çevresinde uyuşma varsa</li>
        <li>Acil servise başvurun: idrar ya da dışkı kontrolünde yeni bir sorun varsa</li>
      </ul>
      {CTA_CARD("Kalça ve bacak ağrınız", "piriformis sendromu")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(PI_SRC)}
    </div>
  </section>
</main>'''

page("piriformis-sendromu.html", "Piriformis Sendromu",
     "Kalçada oturunca artan, bacağın arkasına yayılan ağrı piriformis sendromu mu? Belirtiler, tanının neden zor olduğu, siyatikten farkı, öneriler ve evde altı egzersiz.",
     "piriformis-sendromu.html", NECK_CSS, PI_BODY, "",
     seo_title="Piriformis Sendromu: Belirtiler, Egzersiz ve Siyatikten Farkı | İhsan Eren",
     condition="Piriformis sendromu", faq_items=PI_FAQ)
