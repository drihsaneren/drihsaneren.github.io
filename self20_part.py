# -*- coding: utf-8 -*-
# Kendine iyi bak, 20. tur (26 Aralık 2026): Ayak bileği esneklik testi (diz-duvar) + Haftalık hareket planlayıcısı.
# Betiklerde görünür metin yok. Ortalama değerler McBride 2026 (899 kişi; tam metin açılamadı, 60–79 değerleri Iakovidis 2026'da, tümü fitnessnorms özetinde görüldü).

FAB20 = "  body.t19-on #fab{opacity:0;visibility:hidden;pointer-events:none}\n"
OBS20 = "  if ('IntersectionObserver' in window) new IntersectionObserver(function(e){ document.body.classList.toggle('t19-on', e[e.length - 1].isIntersecting); }, {rootMargin:'-25% 0px -10% 0px'}).observe(box);\n"
AB_CSS = TK_CSS + """
  .ab-r{display:flex;justify-content:space-between;align-items:baseline;color:var(--ink);font-size:17px;margin:14px 0 0}
  .ab-r b{font-family:var(--display);font-weight:400;font-size:30px;color:var(--foil)}
  .tk input[type=range]{width:100%;accent-color:#d8b25e;height:28px;margin:6px 0 0}
  .ab-pic{width:220px;height:150px;display:block;margin:0 auto 10px}
"""
AB_PIC = '<svg class="ab-pic" viewBox="0 0 220 150" aria-hidden="true"><path d="M196 6 V140" stroke="#ece5cf" stroke-opacity=".5" stroke-width="7" stroke-linecap="round"/><path d="M10 140 H196" stroke="#ece5cf" stroke-opacity=".35" stroke-width="4" stroke-linecap="round"/><path d="M96 134 H146" stroke="#8fa476" stroke-width="10" stroke-linecap="round"/><path d="M100 130 L186 74 L112 34" fill="none" stroke="#8fa476" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/><path d="M112 34 L62 84 L30 134 H50" fill="none" stroke="#8fa476" stroke-opacity=".55" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><path d="M152 118 H190 M157 113 L152 118 L157 123 M185 113 L190 118 L185 123" fill="none" stroke="#e2ab47" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'

AB_FAQ = [
    ("Sonucum ortalamanın altında, sorun mu?", "Tek başına hayır. Değerler kişiden kişiye birkaç santimetre değişir; boy ve ayak yapısının etkisi küçüktür. Ağrınız yoksa ve günlük işlerinizi rahat yapıyorsanız bu bilgi yalnızca başlangıç noktasıdır. Eski bir burkulma, kırık ya da çömelme güçlüğü varsa bir uzmana danışabilirsiniz."),
    ("İki ayağım arasında kaç santim fark normaldir?", "Küçük farklar sık görülür. 50 sağlıklı kişiyle yapılan bir çalışmada yaklaşık üçte ikisinde fark 1,5 cm ya da daha azdı; daha büyük bir fark tek başına sorun demek değildir. Fark birkaç ölçümde yineleniyorsa ve o tarafta eski bir yaralanma varsa değerlendirme yararlı olur."),
    ("Bilek esnekliği düşmeyle ilişkili mi?", "Yaş ortalaması yaklaşık 73 olan 90 kişilik bir araştırmada, son bir yılda düşenlerin ortalaması 7,1 cm, düşmeyenlerinki 9,4 cm idi. Bu bir anlık karşılaştırmadır; bilek tutukluğunun düşmeye yol açtığını ya da kimin düşeceğini göstermez."),
    ("Nasıl artırabilirim?", "Baldır germe en basit yoldur: duvara dönük durun, bir bacağınızı geriye alın, topuğu yerde tutarak öne eğilin; sonra aynı hareketi dizinizi bükerek yineleyin. Her birini 20–30 saniye tutun. Bileğin önünde sıkışma ya da ağrı oluyorsa bırakıp danışın."),
]
AB_SRC = [
    "McBride S, Isabelle P-L, Gómez-Carrión Á, et al. " + ext("https://pubmed.ncbi.nlm.nih.gov/41723909/", "International normative values for the weight-bearing lunge test across age and sex in 899 healthy adults") + ". Musculoskelet Sci Pract. 2026;82:103525.",
    ext("https://fitnessnorms.com/flexibility/ankle-dorsiflexion/trend/", "Ankle dorsiflexion (WBLT) changes with age") + ". FitnessNorms (McBride 2026 verileri).",
    "Iakovidis P, Kasimis K, Kamparoudi GM, et al. " + ext("https://www.mdpi.com/2411-5142/11/4/468", "Weight-bearing ankle dorsiflexion in older adults with and without a history of falls: a cross-sectional study of associations with balance, functional mobility, and concern about falling") + ". J Funct Morphol Kinesiol. 2026;11(4):468.",
    "Howe LP, Bampouras TM, North JS, Waldron M. " + ext("https://insight.cumbria.ac.uk/5050/8/Howe_WithinSessionReliability.pdf", "Within-session reliability for inter-limb asymmetries in ankle dorsiflexion range of motion measured during the weight-bearing lunge test") + ". Int J Sports Phys Ther. 2020.",
    "NHS Lothian. " + ext("https://policyonline.nhslothian.scot/wp-content/uploads/2023/03/Big_toe_joint_pain.pdf", "Big toe joint pain (calf stretches)") + ". Mayıs 2022.",
]
_AGES = [("18", "18–29"), ("30", "30–39"), ("40", "40–49"), ("50", "50–59"), ("60", "60–69"), ("70", "70–79")]
AB_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Kendine iyi bak</p>
    <h1>Ayak bileği esneklik testi: dizinizi duvara değdirin</h1>
    <p class="lede">Merdiven inerken, çömelirken ve engebeli yolda ayak bileğiniz öne doğru bükülür. Bu hareketin ne kadar olduğunu bir duvar ve bir cetvelle ölçebilirsiniz. Üç dakika sürer.</p>
    <p class="meta">Son güncelleme: 26 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>~11 cm</b><span>18–49 yaş arasında ortalama uzaklık</span></div>
        <div class="stat"><b>~7 cm</b><span>70–79 yaş arasında ortalama uzaklık</span></div>
        <div class="stat"><b>1,5 cm</b><span>Sağlıklı kişilerin yaklaşık üçte ikisinde iki ayak arasındaki fark bu kadar ya da daha azdı</span></div>
        <div class="stat"><b>899 kişi</b><span>Karşılaştırma değerlerinin alındığı araştırma (Kanada, İspanya, İran)</span></div>
      </div>
    </div>
  </section>

  <section id="nasil">
    <div class="wrap two">
      <div>
        <h2>Nasıl ölçülür?</h2>
        <ul class="dots">
          <li>Çıplak ayakla, duvara dönük durun; ellerinizle duvardan destek alın</li>
          <li>Ayağınızın ucu duvara dik baksın. Dizinizi öne bükerek duvara değdirin; <strong>topuğunuz yerden kalkmasın</strong></li>
          <li>Değiyorsa ayağınızı biraz geri çekip yineleyin</li>
          <li>Topuk kalkmadan dizinizin değdiği en uzak noktada, başparmağınızın ucu ile duvar arasını ölçün</li>
          <li>Öbür ayakla yineleyin</li>
        </ul>
      </div>
      <div>
        {AB_PIC}
        <h2>Şu durumlarda yapmayın</h2>
        <ul class="dots redflags">
          <li>Ayak bileği, baldır ya da Aşil tendonunda yeni yaralanma veya ameliyat</li>
          <li>Bilekte belirgin şişlik ya da üzerine basınca şiddetli ağrı</li>
          <li>Ayakta desteksiz duramayacak kadar dengesizlik</li>
        </ul>
      </div>
    </div>
  </section>

  <section id="test">
    <div class="wrap">
      <p class="eyebrow">Sonucunuz</p>
      <h2>Ölçtüğünüz uzaklığı girin</h2>
      <div class="tk" id="ab">
        <label class="ab-r" for="ab-r"><span>Sağ ayak</span><span><b id="ab-rv">10</b> cm</span></label>
        <input type="range" id="ab-r" min="0" max="20" step="0.5" value="10">
        <label class="ab-r" for="ab-l"><span>Sol ayak</span><span><b id="ab-lv">10</b> cm</span></label>
        <input type="range" id="ab-l" min="0" max="20" step="0.5" value="10">
        <div class="tk-row" style="margin-top:20px" role="group" aria-label="Yaşınız" data-g="age"><span>Yaşınız</span>{"".join(f'<button type="button" data-v="{v}" aria-pressed="{"true" if v == "40" else "false"}">{t}</button>' for v, t in _AGES)}<button type="button" data-v="80" aria-pressed="false">80 ve üzeri</button></div>
        <div class="tk-row" role="group" aria-label="Cinsiyet" data-g="sex"><button type="button" data-v="f" aria-pressed="true">Kadın</button><button type="button" data-v="m" aria-pressed="false">Erkek</button></div>
        <p class="soft" id="ab-w">Ölçtüğünüz uzaklıkları kaydırıcılarla girin; sonuç burada çıkacak.</p>
        <div aria-live="polite" id="ab-res" hidden>
          <p class="tk-out" data-o="avg">Yaşınız ve cinsiyetiniz için araştırmadaki ortalama yaklaşık <b id="ab-m"></b> cm; sizin iki ayağınızın ortalaması <b class="ab-me"></b> cm. Değerler kişiden kişiye birkaç santimetre değişir.</p>
          <p class="tk-out" data-o="old" hidden>İki ayağınızın ortalaması <b class="ab-me"></b> cm. 80 yaş ve üzeri için ortalama göstermiyoruz; bu sayıyı kendi başlangıç noktanız olarak not edin.</p>
          <p class="tk-out" data-o="eq">İki ayağınız arasındaki fark <b class="ab-d"></b> cm. Bu, sık görülen aralıkta.</p>
          <p class="tk-out" data-o="df" hidden>İki ayağınız arasında <b class="ab-d"></b> cm fark var. Sağlıklı kişilerin yaklaşık üçte birinde de 1,5 cm'den büyük fark görülüyor; tek başına sorun demek değildir. Birkaç gün sonra yineleyin; sürüyorsa ya da o tarafta ağrı veya eski bir yaralanma varsa danışın.</p>
        </div>
      </div>
      <p class="soft" style="margin-top:14px">Bu araç tanı koymaz; sonuçlar kaydedilmez.</p>
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(AB_FAQ)}
      <p class="soft" style="margin-top:18px">Baldır gücünüz için <a href="topuk-kaldirma-testi.html">topuk kaldırma testine</a>, eski bir burkulma için <a href="ayak-bilegi-burkulmasi.html">ayak bileği burkulması</a> rehberine bakabilirsiniz.</p>
      {CTA_CARD("Ayak bileği tutukluğunuz", "ayak bileği tutukluğu ve hareket değerlendirmesi")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(AB_SRC)}
    </div>
  </section>
</main>'''
AB_JS = """<script>
(function(){
  var box = document.getElementById('ab'); if (!box) return;
  var $ = function(i){ return document.getElementById(i); }, dec = document.documentElement.lang === 'tr' ? ',' : '.';
  var M = {18:[11.3,11.0],30:[11.4,11.2],40:[10.4,11.0],50:[9.5,10.4],60:[8.0,9.5],70:[6.5,7.4]}, st = {age:'40', sex:'f'};
  function f(x){ return (Math.round(x * 10) / 10).toString().replace('.', dec); }
  function draw(){
    var r = +$('ab-r').value, l = +$('ab-l').value, d = Math.abs(r - l), old = st.age === '80';
    $('ab-rv').textContent = f(r); $('ab-lv').textContent = f(l);
    if (!old) $('ab-m').textContent = f(M[st.age][st.sex === 'f' ? 0 : 1]);
    box.querySelectorAll('.ab-me').forEach(function(e){ e.textContent = f((r + l) / 2); });
    box.querySelectorAll('.ab-d').forEach(function(e){ e.textContent = f(d); });
    var on = {avg: !old, old: old, eq: d <= 1.5, df: d > 1.5};
    box.querySelectorAll('[data-o]').forEach(function(p){ p.hidden = !on[p.getAttribute('data-o')]; });
    box.querySelector('[data-g=sex]').hidden = old;
  }
  box.querySelectorAll('[data-g] button').forEach(function(b){ b.addEventListener('click', function(){
    st[b.parentNode.getAttribute('data-g')] = b.getAttribute('data-v');
    b.parentNode.querySelectorAll('button').forEach(function(x){ x.setAttribute('aria-pressed', x === b); }); draw(); }); });
  function touch(){ $('ab-w').hidden = true; $('ab-res').hidden = false; draw(); }
  ['ab-r','ab-l'].forEach(function(i){ $(i).addEventListener('input', touch); $(i).addEventListener('change', touch); }); draw();
""" + OBS20 + """})();
</script>
"""
page("ayak-bilegi-esneklik-testi.html", "Ayak Bileği Esneklik Testi",
     "Dizinizi duvara değdirerek ayak bileği esnekliğinizi evde ölçün: yaşınıza göre ortalamalar, iki ayak arasındaki fark ve ne zaman danışmalı.",
     "ayak-bilegi-esneklik-testi.html", NECK_CSS + AB_CSS + FAB20, AB_BODY, AB_JS,
     seo_title="Ayak Bileği Esneklik Testi: Diz-Duvar Ölçümü | İhsan Eren",
     about={"@type": "Thing", "name": "Ayak bileği hareketliliği"}, faq_items=AB_FAQ)

# ------------------------------------------------------------------ 2 · HAFTALIK HAREKET PLANLAYICISI
HP_CSS = """
  .hp{border:1px solid var(--line);border-radius:22px;padding:clamp(16px,2.6vw,28px);background:rgba(18,26,16,.45)}
  .hp-age{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 18px}
  .hp-age button{all:unset;box-sizing:border-box;cursor:pointer;padding:11px 18px;border-radius:999px;border:1px solid var(--line-strong);color:var(--ink-soft);font-size:16px}
  .hp-age button[aria-pressed="true"],.hp-tg[aria-pressed="true"]{background:var(--foil)!important;border-color:var(--foil)!important;color:var(--ground)!important;font-weight:600}
  .hp-d{display:grid;grid-template-columns:minmax(96px,120px) minmax(0,1fr);gap:10px 16px;align-items:center;padding:14px 0;border-top:1px solid var(--line)}
  .hp-d>b{color:var(--ink);font-size:17px}
  .hp-c{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
  .hp-c label{display:flex;align-items:center;gap:8px;color:var(--ink-soft);font-size:15px}
  .hp-c select{padding:9px 10px;border-radius:12px;border:1px solid var(--line-strong);background:#1c2819;color:var(--ink);font:inherit;font-size:16px}
  .hp-tg{all:unset;box-sizing:border-box;cursor:pointer;padding:9px 14px;border-radius:999px;border:1px solid var(--line-strong);color:var(--ink-soft);font-size:15px}
  .hp button:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
  .hp-sum{margin-top:20px;padding:20px;border:1px solid var(--foil);border-radius:20px;background:rgba(18,26,16,.6)}
  .hp-m{display:grid;gap:14px;margin:0 0 16px}
  .hp-m p{max-width:none;display:flex;justify-content:space-between;gap:10px;margin:0 0 6px;color:var(--ink);font-size:16px}
  .hp-m div div{height:10px;border-radius:8px;background:rgba(236,229,207,.14);overflow:hidden}
  .hp-m i{display:block;height:100%;width:0;background:#d8b25e;transition:width .3s}
  .hp-m i.ok{background:#8fa476}
  .hp-if{width:100%;box-sizing:border-box;padding:12px 14px;border-radius:12px;border:1px solid var(--line-strong);background:rgba(236,229,207,.04);color:var(--ink);font:inherit;font-size:16px;margin:6px 0 14px}
  .hp-acts{display:flex;flex-wrap:wrap;gap:10px;margin-top:8px}
  .hp-acts button{font:inherit;cursor:pointer}
  .hp [hidden]{display:none!important}
  @media (max-width:520px){.hp-d{grid-template-columns:1fr}}
"""
HP_FAQ = [
    ("Plan yapmak gerçekten işe yarar mı?", "Etkisi küçük. Hareketi ne zaman, nerede ve nasıl yapacağını yazmanın etkisini inceleyen 13 çalışmalık derlemenin 11 makaleyi birleştiren analizinde genel sonuç anlamlı değildi; planın sonradan hatırlatılıp pekiştirildiği çalışmalarda ise küçük bir artış görüldü. Bu yüzden planınızı haftada bir gözden geçirmek, bir kez yazıp unutmaktan daha anlamlı."),
    ("150 dakikaya ulaşamıyorum, boşuna mı?", "Hayır. Az hareket hiç hareket etmemekten iyidir. Yapabildiğiniz süreyle başlayın ve haftadan haftaya birkaç dakika ekleyin."),
    ("Güç egzersizi 150 dakikaya sayılır mı?", "Hayır, ona ek olarak yapılır. Aynı günde de olabilir, ayrı günlerde de."),
    ("Hangi hareketler güç, hangileri denge?", "Güç: lastik bant, ağırlık, sandalyeden kalkma, duvar şınavı. Denge: tek ayak üstünde durma, topuk-burun yürüyüş, tai chi. Hazır program için <a href=\"guc-devresi.html\">evde güç devresi</a> ve <a href=\"denge-antrenmani.html\">denge antrenmanı</a> sayfalarını kullanabilirsiniz."),
]
HP_SRC = [
    "NHS. " + ext("https://www.nhs.uk/live-well/exercise/physical-activity-guidelines-for-adults-aged-19-to-64/", "Physical activity guidelines for adults aged 19 to 64") + ". 22 Mayıs 2024.",
    "NHS. " + ext("https://www.nhs.uk/live-well/exercise/physical-activity-guidelines-older-adults/", "Physical activity guidelines for older adults") + ". 15 Ağustos 2024.",
    "Silva MAV, São-João TM, Brizon VC, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC6235272", "Impact of implementation intentions on physical activity practice in adults: a systematic review and meta-analysis of randomized clinical trials") + ". PLoS One. 2018;13(11):e0206294.",
]
_DAYS = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]
HP_ROWS = "".join(f'''<div class="hp-d" data-d="{i}"><b>{d}</b><div class="hp-c"><label><span>Tempolu hareket</span><select aria-label="{d}: tempolu hareket, dakika">{"".join(f'<option value="{m}">{m}</option>' for m in (0,5,10,15,20,25,30,40,45,50,60,75,90))}</select><span>dk</span></label><button type="button" class="hp-tg" data-k="s" aria-pressed="false">Güç</button><button type="button" class="hp-tg" data-k="b" aria-pressed="false">Denge</button></div></div>''' for i, d in enumerate(_DAYS))
HP_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Kendine iyi bak</p>
    <h1>Haftalık hareket planlayıcısı</h1>
    <p class="lede">“Bu hafta hareket edeceğim” demek kolay, hangi gün ne yapacağını bilmek daha yararlı. Günlerinizi doldurun; araç haftalık hedefe ne kadar yaklaştığınızı göstersin, planınızı isterseniz telefonunuza ya da bir yakınınıza gönderin.</p>
    <p class="meta">Son güncelleme: 26 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>150 dakika</b><span>Haftada en az orta tempoda hareket</span></div>
        <div class="stat"><b>75 dakika</b><span>Tempo yüksekse aynı hedefin karşılığı</span></div>
        <div class="stat"><b>2 gün</b><span>Haftada en az, bütün büyük kas grupları için güç çalışması</span></div>
        <div class="stat"><b>65+</b><span>Bu yaştan sonra haftada en az 2 gün denge çalışması da eklenir</span></div>
      </div>
    </div>
  </section>

  <section id="plan">
    <div class="wrap">
      <p class="eyebrow">Planınız</p>
      <h2>Haftanızı doldurun</h2>
      <div class="hp" id="hp">
        <div class="hp-age" role="group" aria-label="Yaşınız"><button type="button" data-a="0" aria-pressed="true">19–64 yaş</button><button type="button" data-a="1" aria-pressed="false">65 yaş ve üzeri</button></div>
        {HP_ROWS}
        <div class="hp-sum">
          <div class="hp-m">
            <div><p><span>Tempolu hareket</span><span><b id="hp-t">0</b> / 150 dk</span></p><div><i id="hp-ti"></i></div></div>
            <div><p><span>Güç günü</span><span><b id="hp-s">0</b> / 2</span></p><div><i id="hp-si"></i></div></div>
            <div id="hp-bw" hidden><p><span>Denge günü</span><span><b id="hp-b">0</b> / 2</span></p><div><i id="hp-bi"></i></div></div>
          </div>
          <div aria-live="polite">
            <p class="soft" data-m="none">Bir günle başlayın: 10 dakika bile olur.</p>
            <p class="soft" data-m="part" hidden>İyi bir başlangıç. Kalanı küçük parçalarla ekleyebilirsiniz; acele yok.</p>
            <p class="soft" data-m="full" hidden>Planınız haftalık süre ve güç hedeflerini, 65 yaş üstünde denge hedefini de karşılıyor. Uzun süredir hareketsizseniz bu düzeye birkaç haftada, yavaş yavaş çıkın.</p>
            <p class="soft" data-m="one" hidden>Tempolu hareketinizin tamamı bir ya da iki günde toplanmış. Mümkünse haftaya yayın.</p>
          </div>
          <label for="hp-if"><strong>Engel çıkarsa ne yapacaksınız?</strong></label>
          <input class="hp-if" id="hp-if" type="text" maxlength="120" placeholder="Örneğin: yağmur yağarsa evde güç devresi yaparım">
          <div class="hp-acts"><a class="cta" id="hp-wa" href="#" target="_blank" rel="noopener">Planı WhatsApp'la gönder</a><button type="button" class="cta ghost" id="hp-x">Temizle</button></div>
        </div>
      </div>
      <p class="soft" style="margin-top:14px">Plan yalnızca bu tarayıcıda saklanır, bize ulaşmaz. Orta tempo, konuşabildiğiniz ama şarkı söyleyemediğiniz tempodur; <a href="konusma-testi.html">konuşma testiyle</a> deneyebilirsiniz. Tempo yüksekse yaptığınız dakikanın iki katını girin; gönderdiğiniz planda da bu sayı görünür.</p>
    </div>
  </section>

  <section id="uyari">
    <div class="wrap">
      <h2>Başlamadan önce</h2>
      <p class="soft">Kalp, akciğer, böbrek hastalığınız ya da diyabetiniz varsa, gebeyseniz, yakın zamanda ameliyat olduysanız ya da uzun süredir hareketsizseniz planınızı önce hekiminize gösterin.</p>
      <p class="soft"><strong>Hareket ederken durun ve beklemeden 112'yi arayın:</strong> göğüste ağrı ya da baskı, dinlenince geçmeyen nefes darlığı, bayılma, yüzde kayma, kolda güçsüzlük ya da konuşma bozukluğu.</p>
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(HP_FAQ)}
      {CTA_CARD("Size uygun bir hareket planı", "kişisel hareket planı")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(HP_SRC)}
    </div>
  </section>
</main>
<div id="hp-w" hidden><span data-k="h">Haftalık hareket planım:</span><span data-k="m">dk tempolu hareket</span><span data-k="s">güç</span><span data-k="b">denge</span><span data-k="i">Engel çıkarsa:</span></div>'''
HP_JS = """<script>
(function(){
  var box = document.getElementById('hp'); if (!box) return;
  var $ = function(i){ return document.getElementById(i); }, KEY = 'drihsaneren.plan.v1', W = {};
  document.querySelectorAll('#hp-w [data-k]').forEach(function(e){ W[e.getAttribute('data-k')] = e.textContent; });
  var rows = [].slice.call(box.querySelectorAll('[data-d]')), st = {a:0, d:[], i:''};
  function blank(){ return rows.map(function(){ return {m:0, s:0, b:0}; }); }
  st.d = blank();
  try { var o = JSON.parse(localStorage.getItem(KEY)); if (o && o.d && o.d.length === 7) st = {a: o.a ? 1 : 0, d: o.d.map(function(x){ return {m: +x.m || 0, s: x.s ? 1 : 0, b: x.b ? 1 : 0}; }), i: String(o.i || '').slice(0, 120)}; } catch (e) {}
  function meter(n, v, max){ $('hp-' + n).textContent = v; var i = $('hp-' + n + 'i'); i.style.width = Math.min(100, 100 * v / max) + '%'; i.className = v >= max ? 'ok' : ''; }
  function draw(){
    var t = 0, s = 0, b = 0, days = 0, L = [];
    rows.forEach(function(r, k){ var d = st.d[k]; t += d.m; s += d.s; if (st.a) b += d.b; if (d.m) days++;
      r.querySelector('select').value = d.m; r.querySelector('[data-k=s]').setAttribute('aria-pressed', !!d.s);
      var bb = r.querySelector('[data-k=b]'); bb.setAttribute('aria-pressed', !!d.b); bb.hidden = !st.a;
      var p = []; if (d.m) p.push(d.m + ' ' + W.m); if (d.s) p.push(W.s); if (st.a && d.b) p.push(W.b);
      if (p.length) L.push('\\u2022 ' + r.querySelector('b').textContent + ': ' + p.join(' + ')); });
    box.querySelectorAll('[data-a]').forEach(function(x){ x.setAttribute('aria-pressed', +x.getAttribute('data-a') === st.a); });
    meter('t', t, 150); meter('s', s, 2); meter('b', b, 2); $('hp-bw').hidden = !st.a;
    var full = t >= 150 && s >= 2 && (!st.a || b >= 2), any = L.length > 0;
    var on = {none: !any, part: any && !full, full: full, one: t >= 100 && days < 3};
    box.querySelectorAll('[data-m]').forEach(function(p){ p.hidden = !on[p.getAttribute('data-m')]; });
    if ($('hp-if').value !== st.i) $('hp-if').value = st.i;
    var wa = $('hp-wa'); wa.hidden = !any;
    wa.href = 'https://wa.me/?text=' + encodeURIComponent(W.h + '\\n' + L.join('\\n') + (st.i.trim() ? '\\n' + W.i + ' ' + st.i.trim() : ''));
  }
  function save(){ try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} draw(); }
  rows.forEach(function(r, k){
    r.querySelector('select').addEventListener('change', function(){ st.d[k].m = +this.value; save(); });
    r.querySelectorAll('.hp-tg').forEach(function(b){ b.addEventListener('click', function(){ var q = b.getAttribute('data-k'); st.d[k][q] = st.d[k][q] ? 0 : 1; save(); }); }); });
  box.querySelectorAll('[data-a]').forEach(function(b){ b.addEventListener('click', function(){ st.a = +b.getAttribute('data-a'); save(); }); });
  $('hp-if').addEventListener('input', function(){ st.i = this.value; save(); });
  $('hp-x').addEventListener('click', function(){ st.d = blank(); st.i = ''; save(); });
  draw();
""" + OBS20 + """})();
</script>
"""
page("haftalik-hareket-plani.html", "Haftalık Hareket Planlayıcısı",
     "Haftanızı gün gün planlayın: tempolu hareket, güç ve denge. Haftalık 150 dakika hedefine ne kadar yaklaştığınızı görün, planınızı WhatsApp'la gönderin.",
     "haftalik-hareket-plani.html", NECK_CSS + HP_CSS + FAB20, HP_BODY, HP_JS,
     seo_title="Haftalık Hareket Planlayıcısı: 150 Dakika Planı | İhsan Eren",
     about={"@type": "Thing", "name": "Fiziksel aktivite planlama"}, faq_items=HP_FAQ)
