# -*- coding: utf-8 -*-
# Kendine iyi bak, 18. tur (16 Aralık 2026): Konuşma testi. Etkileşim: konuşma durumu + haftalık dakika -> şiddet + 150 dk hedefine katkı.
# Betikte görünür metin yok (yalnız sayılar). Kurallar: CDC/NHS konuşma testi; 1 dk yüksek = 2 dk orta (NHS 150 orta ya da 75 yüksek).

KT_CSS = """
  .kt{border:1px solid var(--line);border-radius:22px;padding:clamp(18px,3vw,30px);background:rgba(18,26,16,.45)}
  .kt-q{font-family:var(--display);font-size:clamp(20px,2.4vw,26px);line-height:1.3;margin:4px 0 12px;color:var(--ink)}
  .kt-pick{display:grid;gap:10px;margin:0 0 20px}
  .kt-pick button{all:unset;box-sizing:border-box;cursor:pointer;padding:14px 18px;border-radius:14px;border:1px solid var(--line-strong);color:var(--ink-soft);font-size:16.5px;line-height:1.45}
  .kt-pick button:hover{border-color:var(--foil);color:var(--ink)}
  .kt-pick button[aria-pressed="true"]{background:var(--foil);border-color:var(--foil);color:var(--ground);font-weight:600}
  .kt-pick button:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
  .kt-bar{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin:0 0 16px}
  .kt-bar span{height:12px;border-radius:8px;background:rgba(236,229,207,.14)}
  .kt-bar span.on{background:#d8b25e}
  .kt-out{padding:14px 18px;border-left:3px solid var(--sage);background:rgba(143,164,118,.1);border-radius:0 12px 12px 0;color:var(--ink);margin:0 0 18px}
  .kt-out b{color:var(--foil)}
  .kt-out.stop{border-left-color:#c96b5a;background:rgba(201,107,90,.12)}
  .kt label.rng{display:flex;justify-content:space-between;gap:12px;align-items:baseline;color:var(--ink);font-size:17px}
  .kt label.rng b{font-family:var(--display);font-size:30px;font-weight:400;color:var(--foil)}
  .kt input[type=range]{width:100%;accent-color:#d8b25e;margin:8px 0 14px;height:28px}
  .kt [hidden]{display:none!important}
"""

KT_FAQ = [
    ("Konuşma testi güvenilir mi?", "Kaba ama işe yarar bir ölçüdür. Çoğu kalp damar hastası olan katılımcılarla yapılmış 10 çalışmayı inceleyen 2022 tarihli bir derleme, kalp damar hastalığında düşük maliyetli bir seçenek olarak uygun buldu; ancak çalışmalar küçüktü ve uygulama biçimleri farklıydı. Laboratuvar ölçümünün yerini tutmaz."),
    ("Nabız ölçmekten farkı ne?", "Cihaz gerektirmez ve o günkü hâlinize göre değişir: uykusuz ya da yorgunsanız aynı tempo daha zor gelir. Nabzınızı ölçmek isterseniz nabız ölçer sayfamızı kullanabilirsiniz."),
    ("Beta bloker kullanıyorum, bu test bana uygun mu?", "Beta blokerler kalp atışını yavaşlatır; bu yüzden alışılmış nabız hedefleri yanıltıcı olabilir. Amerikan Kalp Derneği, ne kadar yorulduğunuza bakmayı da bir yol olarak sayıyor ve orta şiddeti daha hızlı soluduğunuz ama hâlâ konuşabildiğiniz düzey olarak tanımlıyor. Size uygun aralığı hekiminize sorun ve ilacınızı kendiliğinizden bırakmayın."),
    ("Her egzersiz nefes nefese bırakmalı mı?", "Hayır. Haftalık hedefin tamamını orta şiddette tamamlayabilirsiniz. Hafif hareket bu hesaba girmez ama oturmaktan iyidir ve başlamak için uygundur."),
    ("Yokuşta ve merdivende neden hemen nefesim kesiliyor?", "Yokuş ve merdiven, düz yürüyüşten daha fazla çaba ister; temponuz aynı kalsa da şiddet yükselir. Yavaşlayıp yeniden konuşabilir duruma gelebilirsiniz. Eskiden rahat çıktığınız bir yerde nefes darlığınız yeni başladıysa ya da artıyorsa hekiminize başvurun."),
]

KT_SRC = [
    "Centers for Disease Control and Prevention. " + ext("https://www.cdc.gov/physical-activity-basics/measuring/index.html", "How to measure physical activity intensity") + ". 4 Aralık 2025.",
    "NHS. " + ext("https://www.nhs.uk/live-well/exercise/physical-activity-guidelines-for-adults-aged-19-to-64/", "Physical activity guidelines for adults aged 19 to 64") + ".",
    "Bull FC, Al-Ansari SS, Biddle S, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC7719906/", "World Health Organization 2020 guidelines on physical activity and sedentary behaviour") + ". Br J Sports Med. 2020;54(24):1451–1462.",
    "Vieira AM, Martins EM, Althoff A, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC11266803/", "Application and measurement properties of the talk test in cardiopulmonary patients: a systematic review") + ". Rev Cardiovasc Med. 2022;23(7):225.",
    "Ballweg J, Foster C, Porcari J, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC3772610", "Reliability of the talk test as a surrogate of ventilatory and respiratory compensation thresholds") + ". J Sports Sci Med. 2013;12(3):610–611.",
    "American Heart Association. " + ext("https://www.heart.org/en/health-topics/consumer-healthcare/medication-information/how-do-beta-blocker-drugs-affect-exercise", "How do beta blocker drugs affect exercise?") + ". 18 Ocak 2024.",
    "MedlinePlus. " + ext("https://medlineplus.gov/ency/patientinstructions/000094.htm", "Being active when you have heart disease") + ".",
    "NHS. " + ext("https://www.nhs.uk/symptoms/chest-pain/", "Chest pain") + ".",
]

KT_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Kendine iyi bak</p>
    <h1>Konuşma testi: temponuz yeterli mi?</h1>
    <p class="lede">Yürüyüşünüzün size yetip yetmediğini anlamak için saate ya da cihaza gerek yok; sesiniz yeter. Hareket ederken konuşabiliyor musunuz, şarkı söyleyebiliyor musunuz? Aşağıda durumunuzu seçin, temponuzun hafif mi, orta mı, yüksek mi olduğunu ve haftalık hedefe ne kadar yaklaştığınızı görün.</p>
    <p class="meta">Son güncelleme: 16 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>150 dakika</b><span>Yetişkinler için haftada en az orta şiddette hareket</span></div>
        <div class="stat"><b>75 dakika</b><span>Aynı hedefin yüksek şiddette karşılığı</span></div>
        <div class="stat"><b>5–6</b><span>0–10'luk zorlanma ölçeğinde orta şiddet (0 oturmak, 10 sınırınız)</span></div>
        <div class="stat"><b>7–8</b><span>Aynı ölçekte yüksek şiddetin başladığı yer</span></div>
      </div>
    </div>
  </section>

  <section id="test">
    <div class="wrap">
      <p class="eyebrow">Hemen deneyin</p>
      <h2>Hareket ederken hangisi size uyuyor?</h2>
      <div class="kt" id="kt">
        <div class="kt-pick" role="group" aria-label="Hareket ederken hangisi size uyuyor?">
          <button type="button" data-k="1" aria-pressed="false">Konuşabiliyorum, şarkı bile söyleyebilirim</button>
          <button type="button" data-k="2" aria-pressed="true">Konuşabiliyorum ama şarkı söyleyemem</button>
          <button type="button" data-k="3" aria-pressed="false">Birkaç kelimede bir nefes almam gerekiyor</button>
          <button type="button" data-k="4" aria-pressed="false">Göğsümde ağrı ya da baskı, baş dönmesi veya alışılmadık nefes darlığı var</button>
        </div>
        <div class="kt-bar" aria-hidden="true"><span></span><span></span><span></span></div>
        <div aria-live="polite">
        <p class="kt-out" data-p="1" hidden><b>Hafif tempo.</b> Başlangıç, ısınma ve dinlenme günleri için uygundur. Sağlığınız elveriyorsa, konuşabildiğiniz ama şarkı söyleyemediğiniz tempoya yavaş yavaş çıkabilirsiniz.</p>
        <p class="kt-out" data-p="2"><b>Orta tempo.</b> Haftalık 150 dakika hedefi için aranan tempo budur. Nefesiniz hızlanır, ısınırsınız ama sohbet edebilirsiniz.</p>
        <p class="kt-out" data-p="3" hidden><b>Yüksek tempo.</b> Bir dakikası orta temponun yaklaşık iki dakikasına sayılır. Uzun süredir hareketsizseniz ya da bir hastalığınız varsa bu tempoya geçmeden önce hekiminize danışın.</p>
        <p class="kt-out stop" data-p="4" hidden><b>Hemen durun.</b> Göğüs ağrısı şiddetliyse, kola, boyna, çeneye, sırta ya da karna yayılıyorsa ya da terleme, bulantı, baş dönmesi veya nefes darlığı eşlik ediyorsa beklemeden 112'yi arayın. Bunlar yoksa da dinlenin; birkaç dakikada geçmiyor ya da yineliyorsa yine 112'yi arayın. Yakınma geçse bile egzersize dönmeden önce hekiminize başvurun.</p>
        </div>
        <div data-w>
          <label class="rng" for="kt-m"><span>Haftada bu tempoda toplam kaç dakika?</span><b id="kt-n">90</b></label>
          <input type="range" id="kt-m" min="0" max="300" step="5" value="90">
          <p class="kt-out" data-e="lo" hidden>Orta tempo karşılığı <b class="kt-e"></b> dakika. Temel hedefe orta tempoda <b class="kt-d"></b> dakika kaldı; bunu günlere bölebilirsiniz. Az hareket de hiç hareket etmemekten iyidir.</p>
          <p class="kt-out" data-e="hi" hidden>Orta tempo karşılığı <b class="kt-e"></b> dakika. Haftalık temel hedefe ulaştınız. Haftada en az 2 gün kas güçlendirmeyi de ekleyebilirsiniz.</p>
          <p class="kt-out" data-e="li" hidden>Hafif hareket 150 dakikalık hedefe sayılmaz, ama oturmanın yerini alması iyidir. Her yürüyüşün birkaç dakikasını orta tempoda geçirerek başlayabilirsiniz.</p>
        </div>
      </div>
      <p class="soft" style="margin-top:14px">Bu araç bilgilendirme amaçlıdır, tanı koymaz. Verdiğiniz yanıtlar kaydedilmez.</p>
    </div>
  </section>

  <section id="nasil">
    <div class="wrap">
      <h2>Yürürken nasıl denersiniz?</h2>
      <div class="kinds">
        <div class="kind"><span class="n">1</span><h3>Isının</h3><p>Birkaç dakika rahat tempoda yürüyün, sonra hızınızı artırın.</p></div>
        <div class="kind"><span class="n">2</span><h3>Temponuzu tutun</h3><p>Aynı hızda birkaç dakika devam edin; nefesinizin tempoya uyması zaman alır.</p></div>
        <div class="kind"><span class="n">3</span><h3>Yüksek sesle konuşun</h3><p>Yanınızdakine bir iki cümle kurun ya da bildiğiniz bir şeyi ezberden söyleyin. Rahat konuşabiliyor musunuz?</p></div>
        <div class="kind"><span class="n">4</span><h3>Ayarlayın</h3><p>Şarkı söyleyebiliyorsanız ve sağlığınız elveriyorsa biraz hızlanın; cümleyi bitiremiyorsanız yavaşlayın.</p></div>
      </div>
    </div>
  </section>

  <section id="bilim">
    <div class="wrap">
      <h2>Araştırmalar ne gösteriyor?</h2>
      <p class="soft">Hareketin şiddeti arttıkça nefes hızlanır ve konuşmaya kalan nefes azalır; test buna dayanır. Kalp damar hastalarının ağırlıkta olduğu çalışmalarda, rahatça konuşulabilen son basamak, solunumun belirgin hızlanmaya başladığı eşiğe yakın bulundu. 24 sağlıklı gönüllüyle yapılan küçük bir çalışmada ise test tekrarlandığında benzer sonuç verdi, ama eşikleri olduğundan biraz yüksek gösterdi.</p>
      <div class="callout"><p>Yani test yön gösterir, kesin sınır çizmez. Kalp ya da akciğer hastalığınız varsa hekiminizin ya da rehabilitasyon ekibinizin verdiği sınırlar önceliklidir.</p></div>
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(KT_FAQ)}
      <p class="soft" style="margin-top:18px">Nabzınızı ölçmek için <a href="nabiz-olcer.html">nabız ölçer</a>, adım temponuzu tutturmak için <a href="tempolu-yuruyus.html">tempolu yürüyüş metronomu</a>, haftalık hedefler için <a href="hareket.html">Ne kadar hareket yeterli?</a> sayfasına bakabilirsiniz.</p>
    </div>
  </section>

  <section id="uyari">
    <div class="wrap">
      <h2>Ne zaman durmalı?</h2>
      <p class="soft"><strong>Egzersizi bırakın ve beklemeden 112'yi arayın:</strong></p>
      <ul class="dots redflags">
        <li>Şiddetli göğüs ağrısı ya da kola, boyna, çeneye, sırta veya karna yayılan ağrı</li>
        <li>Terleme, bulantı, baş dönmesi ya da nefes darlığıyla birlikte göğüste ağrı, baskı veya sıkışma</li>
        <li>Dinlenince birkaç dakikada geçmeyen ya da yineleyen göğüs ağrısı</li>
        <li>Dinlenince geçmeyen nefes darlığı</li>
        <li>Bayılma</li>
      </ul>
      <p class="soft"><strong>Hemen durup dinlenin; geçmiyorsa 112'yi arayın, geçse de egzersize dönmeden önce hekiminize danışın:</strong></p>
      <ul class="dots redflags">
        <li>Baş dönmesi, bayılacak gibi olma, bulantı ya da düzensiz kalp atışı</li>
        <li>Alıştığınız tempoda yeni başlayan nefes darlığı</li>
      </ul>
      <p class="soft">Uzun süredir hareketsizseniz, gebeyseniz ya da kalp, akciğer veya başka bir süregen hastalığınız varsa yeni bir egzersize başlamadan önce de hekiminize danışın.</p>
      {CTA_CARD("Egzersiz temponuz", "egzersiz temposu ve kişisel hareket planı")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(KT_SRC)}
    </div>
  </section>
</main>'''

KT_JS = """<script>
(function(){
  var box = document.getElementById('kt'); if (!box) return;
  var r = document.getElementById('kt-m'), n = document.getElementById('kt-n'), k = 2;
  var btns = [].slice.call(box.querySelectorAll('.kt-pick button')), bars = box.querySelectorAll('.kt-bar span');
  function each(sel, f){ [].forEach.call(box.querySelectorAll(sel), f); }
  function draw(){
    var m = +r.value, eq = k === 3 ? m * 2 : m, e = k === 1 ? 'li' : (eq >= 150 ? 'hi' : 'lo');
    n.textContent = m;
    each('[data-p]', function(p){ p.hidden = +p.getAttribute('data-p') !== k; });
    each('[data-e]', function(p){ p.hidden = p.getAttribute('data-e') !== e; });
    each('.kt-e', function(x){ x.textContent = eq; });
    each('.kt-d', function(x){ x.textContent = Math.max(0, 150 - eq); });
    box.querySelector('[data-w]').hidden = k === 4;
    [].forEach.call(bars, function(b, i){ b.className = (k < 4 && i < k) ? 'on' : ''; });
  }
  btns.forEach(function(x){ x.addEventListener('click', function(){
    k = +x.getAttribute('data-k'); btns.forEach(function(y){ y.setAttribute('aria-pressed', y === x ? 'true' : 'false'); }); draw(); }); });
  r.addEventListener('input', draw); draw();
})();
</script>
"""

page("konusma-testi.html", "Konuşma Testi",
     "Yürüyüş temponuz yeterli mi? Cihazsız konuşma testiyle egzersizinizin hafif, orta ya da yüksek şiddette olduğunu bulun, haftalık 150 dakika hedefine katkısını görün.",
     "konusma-testi.html", NECK_CSS + KT_CSS, KT_BODY, KT_JS,
     seo_title="Konuşma Testi: Egzersiz Temponuz Yeterli mi? | İhsan Eren",
     about={"@type": "Thing", "name": "Egzersiz şiddeti"}, faq_items=KT_FAQ)
