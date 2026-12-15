# -*- coding: utf-8 -*-
# Kendine iyi bak, 17. tur (15 Aralık 2026): Uzun yolculukta hareket. Etkileşim: araç + süre seç -> mola sayısı ve zaman çizelgesi; risk kutuları.
# Betikte görünür metin yok (yalnız sayılar); bütün metin HTML'de. Kurallar: yolcu -> saatte bir koltukta hareket, 2 saatte bir kalkma (CDC 1–2 saat); sürücü -> 2 saatte bir en az 15 dk mola (Highway Code 91).

_ex2("yl_pump", "dm_toe", "Ayak pompası", "Topuklarınız yerdeyken ayak uçlarınızı yukarı kaldırıp bekleyin. Sonra parmak uçlarınız yerdeyken topuklarınızı kaldırıp bekleyin.", "Her konumda 10 saniye, 5 tekrar")
_ex2("yl_circle", "mt_circle", "Ayak bileği daireleri", "Ayaklarınızı yerden hafifçe kaldırın ve ayak bileklerinizle yavaş daireler çizin. Sonra yönü değiştirin.", "Her yöne 5 daire")
_ex2("yl_knee", "dm_march", "Diz kaldırma", "Sırtınız dik otururken bir dizinizi kaldırın, yavaşça indirin ve diğer bacağa geçin.", "Her bacakla 20 tekrar")
_ex2("yl_shrug", "ly_shrug", "Omuz yuvarlama", "Omuzlarınızı yukarı, geriye ve aşağı doğru yavaşça yuvarlayın, sonra yönü değiştirin.", "Her yöne 5 tekrar")
_ex2("yl_side", "side", "Boynu yana eğme", "Kulağınızı omzunuza doğru yavaşça yaklaştırın, bekleyin ve diğer yana geçin. Araç hareket ederken elinizle çekmeyin.", "Her yana 5 saniye, 5 tekrar")

YOL_CSS = """
  .yol{border:1px solid var(--line);border-radius:22px;padding:clamp(18px,3vw,30px);background:rgba(18,26,16,.45)}
  .yol-q{font-family:var(--display);font-size:clamp(20px,2.4vw,26px);line-height:1.3;margin:4px 0 12px;color:var(--ink)}
  .yol-pick{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 20px}
  .yol-pick button{all:unset;cursor:pointer;padding:10px 18px;border-radius:999px;border:1px solid var(--line-strong);color:var(--ink-soft);font-size:15.5px}
  .yol-pick button:hover{border-color:var(--foil);color:var(--ink)}
  .yol-pick button[aria-pressed="true"]{background:var(--foil);border-color:var(--foil);color:var(--ground);font-weight:600}
  .yol-pick button:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
  .yol label.rng{display:flex;justify-content:space-between;gap:12px;align-items:baseline;color:var(--ink);font-size:17px}
  .yol label.rng b{font-family:var(--display);font-size:30px;font-weight:400;color:var(--foil)}
  .yol input[type=range]{width:100%;accent-color:#d8b25e;margin:8px 0 18px;height:28px}
  .yol-line{position:relative;height:64px;margin:6px 10px 14px}
  .yol-line::before{content:"";position:absolute;left:0;right:0;top:22px;height:4px;border-radius:4px;background:rgba(236,229,207,.16)}
  .yol-line i{position:absolute;top:24px;width:12px;height:12px;border-radius:50%;background:#8fa476;transform:translate(-50%,-50%)}
  .yol-line i.b{width:24px;height:24px;background:#d8b25e}
  .yol-line u{position:absolute;top:42px;transform:translateX(-50%);font-size:12.5px;color:var(--muted);text-decoration:none;font-variant-numeric:tabular-nums}
  .yol-key{display:flex;flex-wrap:wrap;gap:6px 20px;font-size:14.5px;color:var(--ink-soft);margin:0 0 14px;padding:0;list-style:none}
  .yol-key i{display:inline-block;border-radius:50%;background:#8fa476;width:11px;height:11px;margin-right:8px;vertical-align:0}
  .yol-key i.b{width:17px;height:17px;background:#d8b25e;vertical-align:-3px}
  .yol-out{padding:14px 18px;border-left:3px solid var(--sage);background:rgba(143,164,118,.1);border-radius:0 12px 12px 0;color:var(--ink);margin:0}
  .yol-out b{color:var(--foil);font-size:1.15em}
  .yol-risk{margin:24px 0 0;border-top:1px solid var(--line);padding-top:18px}
  .yol-risk label{display:grid;grid-template-columns:24px minmax(0,1fr);gap:10px;align-items:start;padding:8px 0;color:var(--ink-soft);font-size:16px;line-height:1.45;cursor:pointer}
  .yol-risk input{width:19px;height:19px;margin:2px 0 0;accent-color:#d8b25e}
  .yol-warn{margin:12px 0 0;padding:14px 18px;border-left:3px solid #c96b5a;background:rgba(201,107,90,.12);border-radius:0 12px 12px 0;color:var(--ink)}
  .yol [hidden]{display:none!important}
"""

YOL_FAQ = [
    ("Uzun yolculukta pıhtı riski ne kadar?", "Düşüktür. Dünya Sağlık Örgütü'nün araştırmasında 4 saatten uzun süren uçuşlarda mutlak risk yaklaşık 6.000'de 1 bulundu. Risk yolculuk uzadıkça ve kısa sürede birden çok uzun yolculuk yapıldıkça artar; otobüs, araba ve trende de uzun süre hareketsiz oturmak riski artırabilir."),
    ("Koltukta egzersiz yapmak pıhtıyı önler mi?", "Bunu doğrudan sınayan bir çalışma yok. Sağlık kurumları yine de öneriyor, çünkü uzun süre oturunca kanın bacak toplardamarlarında göllenmesi pıhtı oluşumunda rol oynar. Yani iyi bir alışkanlık, ama kesin bir koruma sayılmaz."),
    ("Varis çorabı giymeli miyim?", "Cochrane derlemesinde (2021) varis çorabı uçak yolcularında belirti vermeyen bacak pıhtılarını azalttı; belirti veren pıhtılar üzerindeki etkisi değerlendirilemedi. Kılavuzlar risk etkeni olmayan yolculara rutin olarak önermiyor. Riskiniz yüksekse çorabı, basıncını ve ölçüsünü hekiminizle kararlaştırın; bacak atardamarlarında ciddi daralma olanlarda sakıncalıdır."),
    ("Pıhtıyı önlemek için aspirin içmeli miyim?", "Kendi kendinize başlamayın. Kılavuzlar uzun yolculukta pıhtıdan korunmak için rutin aspirin önermiyor. İlaç gerekip gerekmediğine hekiminiz karar verir."),
    ("Çok su içmek pıhtıyı önler mi?", "Araştırmalar yolculukta susuz kalmakla pıhtı arasında kesin bir bağ göstermedi. Yine de yeterince su içmek makuldür ve zararı beklenmez. Alkol idrarı artırabilir ve daha hareketsiz kalmanıza yol açabilir."),
    ("Boyun yastığı işe yarar mı?", "Bunu gösteren güvenilir bir çalışma bulamadık. Rahat ediyorsanız kullanabilirsiniz; başınızın öne düşmesini önleyen biçimde yerleştirin ve ara ara boynunuzu hareket ettirin."),
]

YOL_SRC = [
    "Centers for Disease Control and Prevention. " + ext("https://cdc.gov/blood-clots/risk-factors/travel.html", "Understanding your risk for blood clots with travel") + ". 15 Mayıs 2024.",
    "Reyes NL, Abe K. " + ext("https://www.cdc.gov/yellow-book/hcp/travel-air-sea/deep-vein-thrombosis-and-pulmonary-embolism.html", "Deep vein thrombosis and pulmonary embolism") + ". CDC Yellow Book 2026. 23 Nisan 2025.",
    "World Health Organization. " + ext("https://www.who.int/news/item/29-06-2007-study-results-released-on-travel-and-blood-clots", "Study results released on travel and blood clots") + ". 29 Haziran 2007.",
    "Kuipers S, Cannegieter SC, Middeldorp S, Robyn L, Büller HR, Rosendaal FR. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC1989755", "The absolute risk of venous thrombosis after air travel: a cohort study of 8,755 employees of international organisations") + ". PLoS Med. 2007;4(9):e290.",
    "Cannegieter SC, Doggen CJM, van Houwelingen HC, Rosendaal FR. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC1551914", "Travel-related venous thrombosis: results from a large population-based case control study (MEGA study)") + ". PLoS Med. 2006;3(8):e307.",
    "Clarke MJ, et al. " + ext("https://www.cochrane.org/CD004002/VASC_compression-stockings-for-preventing-deep-vein-thrombosis-in-airline-passengers", "Compression stockings for preventing deep vein thrombosis in airline passengers") + ". Cochrane Database Syst Rev. 2021;4(4):CD004002.",
    "Schünemann HJ, Cushman M, Burnett AE, et al. " + ext("https://pubmed.ncbi.nlm.nih.gov/30482763/", "American Society of Hematology 2018 guidelines for management of venous thromboembolism: prophylaxis for hospitalized and nonhospitalized medical patients") + ". Blood Adv. 2018;2(22):3198–3225.",
    "Kahn SR, Lim W, Dunn AS, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC3278052", "Prevention of VTE in nonsurgical patients") + ". Chest. 2012;141(2 Suppl):e195S–e226S.",
    "Rabe E, Partsch H, Morrison N, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC7383414/", "Risks and contraindications of medical compression treatment – a critical reappraisal") + ". Phlebology. 2020;35(7):447–460.",
    "NHS. " + ext("https://www.nhs.uk/conditions/deep-vein-thrombosis-dvt/", "DVT (deep vein thrombosis)") + ". 30 Nisan 2026.",
    "Cleveland Clinic Journal of Medicine. " + ext("https://www.ccjm.org/content/78/2/121.full.pdf", "Exercises for air travel") + ". 2011;78(2):121–122.",
    "TravelHealthPro (NaTHNaC). " + ext("https://travelhealthpro.org.uk/factsheet/54/venous-thromboembolism", "Venous thromboembolism") + ". 26 Kasım 2018.",
    "National Blood Clot Alliance. " + ext("https://www.stoptheclot.org/documents/InFlightFitness.pdf", "In-flight fitness") + ".",
    "University Hospitals Bristol. " + ext("https://uhbristol.nhs.uk/media/2240790/effective-back-care.pdf", "Effective back care") + ". Essex Partnership University NHS Foundation Trust. " + ext("https://eput.nhs.uk/wp-content/uploads/2025/03/ep0265-the-best-way-to-deal-with-backpain.pdf", "The best way to deal with back pain") + ". 2017.",
    "GOV.UK. " + ext("https://www.gov.uk/highway-code/rules-for-drivers-and-motorcyclists-89-to-102", "The Highway Code: rules for drivers and motorcyclists (89 to 102)") + ".",
]

YOL_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Kendine iyi bak</p>
    <h1>Uzun yolculukta hareket</h1>
    <p class="lede">Uçakta, otobüste ya da direksiyonda saatlerce oturmak boynu ve beli yorar, bacakları şişirir; seyrek de olsa bacak damarlarında pıhtıya zemin hazırlayabilir. Yolculuğunuzu seçin, size ne zaman kıpırdanıp ne zaman kalkacağınızı gösteren bir plan çıkaralım. Aşağıda koltuktan kalkmadan yapabileceğiniz beş hareketi ve bilmeniz gereken pıhtı belirtilerini de bulabilirsiniz.</p>
    <p class="meta">Son güncelleme: 15 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>4 saat</b><span>Bundan uzun süre hareketsiz oturmak, hangi araçta olursa olsun pıhtı riskini artırabilir</span></div>
        <div class="stat"><b>~6.000'de 1</b><span>4 saatten uzun uçuşlarda pıhtı riski (DSÖ); yani düşük</span></div>
        <div class="stat"><b>1–2 saatte bir</b><span>Yolcular için kalkıp yürüme önerisi (CDC)</span></div>
        <div class="stat"><b>2 saatte 15 dk</b><span>Sürücüler için en az mola önerisi (Birleşik Krallık karayolu kuralları)</span></div>
      </div>
    </div>
  </section>

  <section id="plan">
    <div class="wrap">
      <p class="eyebrow">Yolculuk planınız</p>
      <h2>Ne zaman kıpırdanmalı, ne zaman kalkmalı?</h2>
      <div class="yol" id="yol">
        <p class="yol-q">Nasıl yolculuk ediyorsunuz?</p>
        <div class="yol-pick" role="group" aria-label="Nasıl yolculuk ediyorsunuz?">
          <button type="button" data-k="y" aria-pressed="true">Uçak, otobüs ya da tren</button>
          <button type="button" data-k="s" aria-pressed="false">Araba kullanıyorum</button>
        </div>
        <label class="rng" for="yol-h"><span>Yolculuk kaç saat sürecek?</span><b id="yol-n">6</b></label>
        <input type="range" id="yol-h" min="3" max="14" step="1" value="6">
        <div class="yol-line" aria-hidden="true"></div>
        <div data-p="y">
          <ul class="yol-key"><li><i></i>Koltukta hareket</li><li><i class="b"></i>Kalkıp birkaç dakika yürüme</li></ul>
          <p class="yol-out">Bu yolculukta <b class="o-s">3</b> kez koltukta hareket edin ve <b class="o-b">2</b> kez kalkıp yürüyün. Kalkamıyorsanız o sırada da koltuk hareketlerini yapın. Uçakta kemer ikaz ışığı yanarken kalkmayın.</p>
        </div>
        <div data-p="s" hidden>
          <ul class="yol-key"><li><i class="b"></i>En az 15 dakika mola</li></ul>
          <p class="yol-out">Bu yolculukta en az <b class="o-b">2</b> mola planlayın. Her molada araçtan inip yürüyün ve gerinin. Aşağıdaki hareketleri yalnızca araç park hâlindeyken yapın. Yola yorgun çıkmayın, gece yarısı ile sabah 6 arasında uzun yol yapmaktan kaçının; uykunuz gelirse güvenli bir yerde durun. Çok uzun yolu sürücü değiştirerek ya da geceleyerek bölebilirsiniz.</p>
        </div>
        <div class="yol-risk">
          <p class="yol-q">Bunlardan biri sizde var mı?</p>
          <label><input type="checkbox"><span>Daha önce bacağımda ya da akciğerimde pıhtı oldu veya ailemde pıhtı öyküsü ya da bilinen bir pıhtılaşma bozukluğum var</span></label>
          <label><input type="checkbox"><span>Son 3 ayda ameliyat ya da ciddi bir yaralanma geçirdim veya hastanede yattım</span></label>
          <label><input type="checkbox"><span>Kanserim var ya da yakın zamanda kanser tedavisi gördüm</span></label>
          <label><input type="checkbox"><span>Gebeyim ya da son 3 ayda doğum yaptım</span></label>
          <label><input type="checkbox"><span>Östrojen içeren bir ilaç kullanıyorum (doğum kontrol hapı ya da hormon tedavisi)</span></label>
          <label><input type="checkbox"><span>Hareketim çok kısıtlı ya da beden kitle indeksim 30 veya üzerinde</span></label>
          <p class="yol-warn" hidden>Bu durumlar pıhtı riskini artırabilir. 4 saatten uzun bir yolculuktan önce hekiminizle görüşün; varis çorabı ya da başka bir önlem gerekip gerekmediğine birlikte karar verebilirsiniz.</p>
        </div>
      </div>
    </div>
  </section>

  <section id="egzersizler">
    <div class="wrap">
      <p class="eyebrow">Koltukta</p>
      <h2>Yerinizden kalkmadan beş hareket</h2>
      <p class="soft">Sayılar hasta broşürlerinden uyarlandı ve uzman önerisidir. Uyanıkken yaklaşık saatte bir yapabilirsiniz. Araba kullanırken yapmayın.</p>
      {ex_grid(["yl_pump", "yl_circle", "yl_knee", "yl_shrug", "yl_side"])}
    </div>
  </section>

  <section id="rahat">
    <div class="wrap two">
      <div>
        <h2>Boyun ve bel için</h2>
        <ul class="dots">
          <li>Bel boşluğunuzu küçük bir yastık ya da katlanmış giysiyle desteklemeyi deneyebilirsiniz.</li>
          <li>Aynı duruşta kalmayın; oturuşunuzu sık sık değiştirin.</li>
          <li>Direksiyondaysanız koltuğu ve aynaları kamburlaşmadan oturabileceğiniz biçimde ayarlayın. Koltuk başlığını doğru yükseklikte tutun; çarpışmada boyun yaralanması riskini azaltır.</li>
        </ul>
      </div>
      <div>
        <h2>Bacaklar için</h2>
        <ul class="dots">
          <li>Mümkünse koridor tarafını seçin; kalkmak kolaylaşır.</li>
          <li>Koltuğun altına çanta koyup ayak alanınızı daraltmayın.</li>
          <li>Bol ve rahat giysiler giyin.</li>
          <li>Su için, alkolü sınırlayın.</li>
        </ul>
      </div>
    </div>
  </section>

  <section id="bilim">
    <div class="wrap">
      <h2>Araştırmalar ne gösteriyor?</h2>
      <p class="soft">Uluslararası kuruluşlarda çalışan 8.755 kişinin izlendiği bir araştırmada, 4 saatten uzun yaklaşık 4.650 uçuşta bir pıhtı görüldü; uçuş süresi ve art arda uçuş sayısı arttıkça risk yükseldi. Başka bir büyük çalışmada uzun yolculuk yapanlarda risk, yapmayanlara göre yaklaşık iki kattı ve araba, otobüs ya da tren yolculuklarında da benzer bir ilişki görüldü. Yolculukla ilişkili pıhtıların çoğu ilk iki hafta içinde ortaya çıkıyor ve bu kişilerin büyük çoğunluğunda önceden bir risk etkeni bulunuyor.</p>
      <div class="callout"><p>Hareket etmenin pıhtıyı önlediği bir klinik çalışmayla gösterilmedi. Kurumlar yine de makul buluyor, çünkü kanın bacak toplardamarlarında göllenmesi pıhtı oluşumunda rol oynar.</p></div>
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(YOL_FAQ)}
      <p class="soft" style="margin-top:18px">Masa başında uzun süre oturuyorsanız <a href="mola-zamanlayicisi.html">mola zamanlayıcısı</a>, günlük oturma süreniz için <a href="oturma-suresi.html">oturma süresi hesaplayıcısı</a> işinize yarayabilir.</p>
    </div>
  </section>

  <section id="uyari">
    <div class="wrap">
      <h2>Pıhtı belirtileri</h2>
      <p class="soft">Belirtiler yolculuk sırasında ya da sonraki haftalarda başlayabilir.</p>
      <p class="soft"><strong>Hemen 112'yi arayın (uçaktaysanız kabin ekibine haber verin):</strong></p>
      <ul class="dots redflags">
        <li>Açıklanamayan nefes darlığı</li>
        <li>Göğüs ağrısı (özellikle nefes alınca ya da öksürünce artan)</li>
        <li>Çok hızlı ya da düzensiz kalp atışı</li>
        <li>Kan tükürme, sersemlik ya da bayılma</li>
      </ul>
      <p class="soft"><strong>Aynı gün hekime başvurun:</strong></p>
      <ul class="dots redflags">
        <li>Tek bacakta, çoğunlukla baldırda ya da uylukta zonklayan ağrı</li>
        <li>Tek bacakta şişlik, sıcaklık, kızarıklık ya da koyulaşma</li>
      </ul>
      <p class="soft">İki ayakta birden görülen hafif şişlik uzun oturmaktan sonra sıktır ve genellikle yürüyünce azalır; geçmiyorsa hekiminize danışın. Pıhtı seyrek olarak iki bacakta birden de olabilir. Nefes darlığı ya da göğüs ağrısı varsa hastaneye kendiniz araç kullanarak gitmeyin.</p>
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(YOL_SRC)}
    </div>
  </section>
</main>'''

YOL_JS = """<script>
(function(){
  var box = document.getElementById('yol'); if (!box) return;
  var r = document.getElementById('yol-h'), n = document.getElementById('yol-n'), line = box.querySelector('.yol-line');
  var btns = [].slice.call(box.querySelectorAll('.yol-pick button')), warn = box.querySelector('.yol-warn'), k = 'y';
  function set(sel, v){ [].forEach.call(box.querySelectorAll(sel), function(e){ e.textContent = v; }); }
  function dot(h, H, big){
    var i = document.createElement('i'); if (big) i.className = 'b'; i.style.left = (100 * h / H) + '%'; line.appendChild(i);
    if (big || H <= 8){ var u = document.createElement('u'); u.textContent = h; u.style.left = (100 * h / H) + '%'; line.appendChild(u); }
  }
  function draw(){
    var H = +r.value, s = 0, b = 0; n.textContent = H; line.innerHTML = '';
    for (var h = 1; h < H; h++){
      if (h % 2 === 0){ b++; dot(h, H, true); }
      else if (k === 'y'){ s++; dot(h, H, false); }
    }
    set('.o-s', s); set('.o-b', b);
    [].forEach.call(box.querySelectorAll('[data-p]'), function(p){ p.hidden = p.getAttribute('data-p') !== k; });
  }
  btns.forEach(function(x){ x.addEventListener('click', function(){
    k = x.getAttribute('data-k'); btns.forEach(function(y){ y.setAttribute('aria-pressed', y === x ? 'true' : 'false'); }); draw(); }); });
  r.addEventListener('input', draw);
  box.querySelector('.yol-risk').addEventListener('change', function(){ warn.hidden = !box.querySelector('.yol-risk input:checked'); });
  draw();
})();
</script>
"""

page("uzun-yolculuk.html", "Uzun Yolculukta Hareket",
     "Uçak, otobüs ve arabada uzun yolculuk planı: ne zaman hareket etmeli, ne zaman mola vermeli; koltukta beş hareket, pıhtı riski ve uyarı işaretleri.",
     "uzun-yolculuk.html", NECK_CSS + YOL_CSS, YOL_BODY, YOL_JS,
     seo_title="Uzun Yolculukta Hareket: Uçak, Otobüs ve Araba İçin Plan | İhsan Eren",
     condition="Yolculukla ilişkili toplardamar pıhtısı", faq_items=YOL_FAQ)
