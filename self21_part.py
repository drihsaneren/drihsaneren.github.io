# -*- coding: utf-8 -*-
# Kendine iyi bak, 21. tur (26 Aralık 2026): 30 saniye kol bükme testi (Rikli & Jones) + Baston ve yürüteç ayarı.
# Betiklerde görünür metin yok. self19'daki TK_CSS'i, self20'deki FAB20/OBS20'yi kullanır.

AC_CSS = TK_CSS + """
  .ac-pic{width:200px;height:170px;display:block;margin:0 auto 12px}
  .ac-st{display:flex;align-items:center;justify-content:center;gap:18px;margin:8px 0 18px}
  .ac-st button{all:unset;box-sizing:border-box;cursor:pointer;width:54px;height:54px;border-radius:50%;border:1px solid var(--foil);color:var(--foil);font-size:28px;line-height:52px;text-align:center}
  .ac-st button:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
  .ac-st b{font-family:var(--display);font-weight:400;font-size:54px;color:var(--ink);min-width:76px;text-align:center;font-variant-numeric:tabular-nums}
"""
AC_PIC = '<svg class="ac-pic" viewBox="0 0 200 170" aria-hidden="true"><path d="M20 160 H180" stroke="#ece5cf" stroke-opacity=".35" stroke-width="4" stroke-linecap="round"/><path d="M52 104 H112 M58 104 V160 M106 104 V160 M52 104 V50" fill="none" stroke="#ece5cf" stroke-opacity=".5" stroke-width="5" stroke-linecap="round"/><circle cx="84" cy="24" r="13" fill="#8fa476"/><path d="M82 42 L80 98 H126 V156 H138" fill="none" stroke="#8fa476" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/><path d="M82 50 L88 84" stroke="#8fa476" stroke-width="9" stroke-linecap="round"/><path d="M88 84 L96 122" stroke="#8fa476" stroke-opacity=".4" stroke-width="8" stroke-linecap="round"/><path d="M88 84 L112 52" stroke="#8fa476" stroke-width="8" stroke-linecap="round"/><path d="M103 42 L122 57" stroke="#e2ab47" stroke-width="12" stroke-linecap="round"/><path d="M118 116 C140 104 146 84 138 66 M130 70 L137 64 L143 73" fill="none" stroke="#e2ab47" stroke-width="3" stroke-dasharray="6 5" stroke-linecap="round" stroke-linejoin="round"/></svg>'

AC_FAQ = [
    ("Evde ağırlığım yok, ne kullanabilirim?", "Sapından rahatça tutabildiğiniz bir torbaya ya da bidona su koyup mutfak tartısında tartın: kadınlarda 2,3 kg, erkeklerde 3,6 kg. Farklı bir ağırlık kullanırsanız sonucunuz tablodaki sayılarla karşılaştırılamaz, ama aynı ağırlıkla kendi gelişiminizi izleyebilirsiniz."),
    ("60 yaşından gencim, sonucum ne anlatır?", "Bu testin karşılaştırma değerleri 60–94 yaş için hazırlandı. Daha gençseniz sayınızı yalnızca kendi önceki sonucunuzla karşılaştırın."),
    ("Sayım düşük çıktı, ne yapmalıyım?", "Tek bir ölçüm tanı değildir. Birkaç gün sonra yineleyin. Haftada en az iki gün kol, omuz ve bacak kaslarını çalıştırmak iyi bir başlangıçtır; <a href=\"guc-devresi.html\">evde güç devresi</a> sayfasını kullanabilirsiniz. Güçsüzlük yeni başladıysa, tek taraftaysa ya da giderek artıyorsa hekime başvurun."),
    ("Ne sıklıkla yinelemeliyim?", "Güç birkaç günde değişmez. Düzenli çalışıyorsanız 6–8 haftada bir, aynı ağırlık ve aynı sandalyeyle yinelemek yeterlidir; bu aralık genel bir öneridir."),
]
AC_SRC = [
    "Rikli RE, Jones CJ. Development and validation of a functional fitness test for community-residing older adults. J Aging Phys Act. 1999;7(2):129–161.",
    "Rikli RE, Jones CJ. Functional fitness normative scores for community-residing older adults, ages 60–94. J Aging Phys Act. 1999;7(2):162–181.",
    "FROG. " + ext("https://www.swhealth.ne.gov/pdfs/healthylifestyle/frog/FROG-Senior-Fitness-Test-Kit.pdf", "Senior Fitness Test Kit (kol bükme testi ve yaş tabloları)") + ".",
    "Topend Sports. " + ext("https://topendsports.com/testing/tests/arm-curl.htm", "Arm curl test") + " (Jones ve Rikli 2002 değerleri).",
    "Canadian Lung Association. " + ext("https://www.lung.ca/sites/default/files/VPR/Arm%20curl%20ENG.pdf", "Arm curl test") + ".",
    "Duke Aging Center. " + ext("https://agingcenter.duke.edu/sites/default/files/2025-12/30_second_arm_curl_asynchronous_video_instructions_final.pdf", "30 second arm curl test: video instructions") + ". Aralık 2025.",
]
_AC_AGES = [("0", "60 altı"), ("60", "60–64"), ("65", "65–69"), ("70", "70–74"), ("75", "75–79"), ("80", "80–84"), ("85", "85–89"), ("90", "90–94"), ("95", "95 ve üzeri")]
AC_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Kendine iyi bak</p>
    <h1>30 saniye kol bükme testi</h1>
    <p class="lede">Market torbası taşımak, torununuzu kucağınıza almak, tencereyi ocağa koymak: hepsi kol gücü ister. Bir sandalye ve küçük bir ağırlıkla 30 saniyede kaç kez kol bükebildiğinizi sayın, yaşınızdakilerle karşılaştırın.</p>
    <p class="meta">Son güncelleme: 26 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>30 saniye</b><span>Testin süresi</span></div>
        <div class="stat"><b>2,3 kg</b><span>Kadınlar için ağırlık (5 libre)</span></div>
        <div class="stat"><b>3,6 kg</b><span>Erkekler için ağırlık (8 libre)</span></div>
        <div class="stat"><b>60–94 yaş</b><span>Karşılaştırma değerlerinin kapsadığı yaşlar</span></div>
      </div>
    </div>
  </section>

  <section id="nasil">
    <div class="wrap two">
      <div>
        <h2>Nasıl yapılır?</h2>
        <ul class="dots">
          <li>Kolçaksız, sağlam bir sandalyeye dik oturun; ayaklarınız yere tam bassın</li>
          <li>Ağırlığı daha güçlü elinize alın; kolunuz yanda sarksın, avucunuz gövdenize baksın</li>
          <li>Üst kolunuzu gövdenize yaslayın. Dirseğinizi bükerken avucunuzu yukarı çevirin</li>
          <li>Sonra kolunuzu <strong>tam düzeltin</strong>: bu bir tekrardır</li>
          <li>Önce ağırlıksız 2–3 deneme yapın. Nefesinizi tutmayın</li>
        </ul>
      </div>
      <div>
        {AC_PIC}
        <h2>Şu durumlarda yapmayın</h2>
        <ul class="dots redflags">
          <li>Kol, omuz ya da bilekte yeni yaralanma, kırık ya da ameliyat</li>
          <li>Son haftalarda kalp krizi, kalp ya da göğüs ameliyatı; hekiminizin ağırlık kaldırmayı yasaklaması</li>
          <li>Bugün göğüs ağrısı, dinlenirken nefes darlığı ya da çok yüksek tansiyon</li>
        </ul>
      </div>
    </div>
  </section>

  <section id="test">
    <div class="wrap">
      <p class="eyebrow">Test</p>
      <h2>Süreyi başlatın, tekrarlarınızı sayın</h2>
      <div class="tk" id="ac">
        <div class="tk-dial"><div class="tk-n" id="ac-n">30</div><p class="tk-cue" id="ac-cue" aria-live="polite">Ağırlığı elinize alın, öbür elinizle başlatın</p></div>
        <button type="button" class="tk-go" id="ac-go">Başla</button>
        <p class="soft" style="margin:16px 0">Araç süreyi tutar, tekrarları siz sayarsınız. Hızlı ama kontrollü yapın; ağırlığı savurmayın. Ağrı ya da baş dönmesi olursa bırakın; göğüs ağrısı ya da nefes darlığı olursa durun ve 112'yi arayın.</p>
        <div class="tk-row" role="group" aria-label="Ses"><button type="button" id="ac-snd" aria-pressed="false">Sesli geri sayım</button></div>
        <p class="soft" style="text-align:center;margin:18px auto 0"><strong>Kaç tekrar yaptınız?</strong></p>
        <div class="ac-st"><button type="button" id="ac-m" aria-label="Bir azalt">−</button><b id="ac-v" aria-live="polite">0</b><button type="button" id="ac-p" aria-label="Bir artır">+</button></div>
        <div class="tk-row" role="group" aria-label="Yaşınız" data-g="age"><span>Yaşınız</span>{"".join(f'<button type="button" data-v="{v}" aria-pressed="false">{t}</button>' for v, t in _AC_AGES)}</div>
        <div class="tk-row" role="group" aria-label="Cinsiyet" data-g="sex"><button type="button" data-v="f" aria-pressed="false">Kadın</button><button type="button" data-v="m" aria-pressed="false">Erkek</button></div>
        <div class="tk-row" role="group" aria-label="Ağırlık" data-g="w"><span>Kullandığınız ağırlık</span><button type="button" data-v="1" aria-pressed="true">Önerilen (kadın 2,3 kg, erkek 3,6 kg)</button><button type="button" data-v="0" aria-pressed="false">Başka bir ağırlık</button></div>
        <div aria-live="polite">
          <p class="soft" data-o="none">Tekrar sayınızı girin, yaşınızı ve cinsiyetinizi seçin; karşılaştırma burada çıkacak. Hiç yapamadıysanız bunu hekiminize ya da fizyoterapistinize söyleyin.</p>
          <p class="tk-out" data-o="lo" hidden>Sonucunuz <b class="ac-b"></b> tekrar. Yaşınız ve cinsiyetiniz için olağan aralık <span class="ac-rg"></span>; sizinki bunun altında. Birkaç gün sonra yineleyin ve kol gücünüzü çalıştırmaya başlayın.</p>
          <p class="tk-out" data-o="in" hidden>Sonucunuz <b class="ac-b"></b> tekrar. Yaşınız ve cinsiyetiniz için olağan aralıktasınız (<span class="ac-rg"></span>).</p>
          <p class="tk-out" data-o="hi" hidden>Sonucunuz <b class="ac-b"></b> tekrar. Yaşınız ve cinsiyetiniz için olağan aralığın (<span class="ac-rg"></span>) üstünde.</p>
          <p class="tk-out" data-o="own" hidden>Sonucunuz <b class="ac-b"></b> tekrar. Yaşınız ya da kullandığınız ağırlık tablonun dışında; bu sayıyı ağırlığıyla birlikte not edin ve kendi başlangıç noktanız olarak kullanın.</p>
        </div>
      </div>
      <p class="soft" style="margin-top:14px">Değerler ABD'de evinde yaşayan yaşlı yetişkinlerden elde edildi; Türkiye için ayrı bir tablo kullanmadık. Bu araç tanı koymaz; sonuçlar kaydedilmez.</p>
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(AC_FAQ)}
      <p class="soft" style="margin-top:18px">Bacak gücünüz için <a href="sandalye-testi.html">30 saniye sandalye testi</a> aynı test serisinin parçasıdır. Kas kaybından kuşkulanıyorsanız <a href="sarkopeni.html">sarkopeni</a> rehberine bakın.</p>
      {CTA_CARD("Kol gücünüz ve günlük işler", "kol gücü değerlendirmesi ve güçlendirme")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(AC_SRC)}
    </div>
  </section>
</main>
<div id="ac-s" hidden><span data-k="ready">Hazırlanın</span><span data-k="run">Bükün, düzeltin, sayın</span><span data-k="end">Süre doldu. Tekrar sayınızı aşağıya girin.</span><span data-k="stop">Durdur</span><span data-k="start">Başla</span><span data-k="off">Durduruldu. Dinlenip yeniden başlayabilirsiniz.</span></div>'''
AC_JS = """<script>
(function(){
  var box = document.getElementById('ac'); if (!box) return;
  var $ = function(i){ return document.getElementById(i); }, S = {};
  document.querySelectorAll('#ac-s [data-k]').forEach(function(e){ S[e.getAttribute('data-k')] = e.textContent; });
  var N = {m:{60:[16,22],65:[15,21],70:[14,21],75:[13,19],80:[13,19],85:[11,17],90:[10,14]}, f:{60:[13,19],65:[12,18],70:[12,17],75:[11,17],80:[10,16],85:[10,15],90:[8,13]}};
  var st = {age:null, sex:null, w:'1'}, v = 0, run = false, t0 = 0, tm = 0, last = -1, snd = false, ac = null, wl = null, LEAD = 5, DUR = 30;
  function beep(f, d){ if (!snd || !ac) return; var o = ac.createOscillator(), g = ac.createGain(); o.frequency.value = f; g.gain.setValueAtTime(.18, ac.currentTime); g.gain.exponentialRampToValueAtTime(.001, ac.currentTime + d); o.connect(g); g.connect(ac.destination); o.start(); o.stop(ac.currentTime + d + .02); }
  function audio(){ if (snd && !ac) { var C = window.AudioContext || window.webkitAudioContext; if (C) ac = new C(); } if (ac && ac.state === 'suspended') ac.resume(); }
  function lock(on){ if (on && navigator.wakeLock) navigator.wakeLock.request('screen').then(function(w){ if (run) wl = w; else w.release(); }).catch(function(){}); if (!on && wl) { wl.release(); wl = null; } }
  function draw(){
    var r = st.sex && st.age ? N[st.sex][st.age] : null, out = st.age === '0' || st.age === '95', own = out || st.w === '0', k = !v || !st.age || !(own || st.sex) ? 'none' : own ? 'own' : v < r[0] ? 'lo' : v > r[1] ? 'hi' : 'in';
    $('ac-v').textContent = v;
    box.querySelectorAll('[data-o]').forEach(function(p){ p.hidden = p.getAttribute('data-o') !== k; });
    box.querySelectorAll('.ac-b').forEach(function(e){ e.textContent = v; });
    if (r) box.querySelectorAll('.ac-rg').forEach(function(e){ e.textContent = r[0] + '\\u2013' + r[1]; });
  }
  function end(msg){ run = false; clearInterval(tm); lock(false); $('ac-go').textContent = S.start; $('ac-go').classList.remove('on'); $('ac-cue').textContent = msg; }
  function tick(){
    var s = Math.floor((performance.now() - t0) / 1000); if (s === last) return; last = s;
    if (s < LEAD) { $('ac-n').textContent = LEAD - s; $('ac-cue').textContent = S.ready; beep(440, .12); return; }
    var left = DUR + LEAD - s;
    if (left <= 0) { $('ac-n').textContent = '0'; beep(988, .5); end(S.end); return; }
    if (left === DUR) { $('ac-cue').textContent = S.run; beep(880, .35); } else if (left <= 3) beep(587, .12);
    $('ac-n').textContent = left;
  }
  $('ac-go').addEventListener('click', function(){
    if (run) { end(S.off); $('ac-n').textContent = DUR; return; }
    audio(); run = true; last = -1; t0 = performance.now(); this.textContent = S.stop; this.classList.add('on'); lock(true); tick(); tm = setInterval(tick, 60);
  });
  document.addEventListener('visibilitychange', function(){ if (document.hidden && run) { end(S.off); $('ac-n').textContent = DUR; } });
  $('ac-snd').addEventListener('click', function(){ snd = !snd; this.setAttribute('aria-pressed', snd); audio(); });
  $('ac-p').addEventListener('click', function(){ v = Math.min(60, v + 1); draw(); });
  $('ac-m').addEventListener('click', function(){ v = Math.max(0, v - 1); draw(); });
  box.querySelectorAll('[data-g] button').forEach(function(b){ b.addEventListener('click', function(){
    st[b.parentNode.getAttribute('data-g')] = b.getAttribute('data-v');
    b.parentNode.querySelectorAll('button').forEach(function(x){ x.setAttribute('aria-pressed', x === b); }); draw(); }); });
  draw();
""" + OBS20 + """})();
</script>
"""
page("kol-bukme-testi.html", "30 Saniye Kol Bükme Testi",
     "Kol gücünüzü evde ölçün: 30 saniyede kaç kez kol bükebiliyorsunuz? Süre tutucu, doğru ağırlık ve 60–94 yaş için karşılaştırma değerleri.",
     "kol-bukme-testi.html", NECK_CSS + AC_CSS + FAB20, AC_BODY, AC_JS,
     seo_title="30 Saniye Kol Bükme Testi: Kol Gücünüzü Ölçün | İhsan Eren",
     about={"@type": "Thing", "name": "Üst vücut kas gücü"}, faq_items=AC_FAQ)

# ------------------------------------------------------------------ 2 · BASTON VE YÜRÜTEÇ AYARI
BT_CSS = TK_CSS + """
  .bt-pic{width:190px;height:220px;display:block;margin:0 auto 10px}
  .bt-f{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:0 0 16px}
  .bt-f label{color:var(--ink-soft);font-size:15px;display:flex;flex-direction:column;justify-content:space-between;gap:8px}
  .bt-f input{width:100%;box-sizing:border-box;padding:12px 14px;border-radius:12px;border:1px solid var(--line-strong);background:rgba(236,229,207,.04);color:var(--ink);font:inherit;font-size:18px}
  .tk h3{margin:0 0 12px;color:var(--ink)}
  .tk h3:not(:first-child){margin-top:28px;padding-top:24px;border-top:1px solid var(--line)}
  .bt-steps{margin:0 0 6px;padding-left:24px;color:var(--ink);display:grid;gap:8px}
  @media (max-width:420px){.bt-f{grid-template-columns:1fr}}
"""
BT_PIC = '<svg class="bt-pic" viewBox="0 0 190 220" aria-hidden="true"><path d="M20 212 H170" stroke="#ece5cf" stroke-opacity=".35" stroke-width="4" stroke-linecap="round"/><circle cx="82" cy="24" r="14" fill="#8fa476"/><path d="M82 44 V116 M82 116 L70 206 H84 M82 116 L98 206 H112" fill="none" stroke="#8fa476" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/><path d="M82 52 L108 84 L122 112" fill="none" stroke="#8fa476" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><path d="M110 114 H138 M126 114 V204" stroke="#e2ab47" stroke-width="7" stroke-linecap="round"/><rect x="120" y="202" width="12" height="9" rx="3" fill="#ece5cf"/><path d="M144 114 H160 M144 211 H160 M152 120 V205 M147 125 L152 119 L157 125 M147 200 L152 206 L157 200" fill="none" stroke="#ece5cf" stroke-opacity=".75" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'

BT_FAQ = [
    ("Bastonu neden ağrılı bacağımın öbür tarafında tutuyorum?", "Yürürken kollarımız karşı bacakla birlikte öne gider. Baston sağlam taraftaki elde olunca ağrılı bacağınızla aynı anda yere basar ve yükü onunla paylaşır."),
    ("Dirseğim dümdüz ya da çok bükük, ne yapmalıyım?", "Sapı tutarken dirseğiniz hafifçe, yaklaşık 15–30 derece bükük olmalı. Dümdüzse baston kısa, çok bükükse ya da omzunuz kalkıyorsa uzundur."),
    ("Baston mu, yürüteç mi?", "Baston hafif denge sorunu ya da tek bacakta ağrı için uygundur; ağırlığınızın çoğunu taşımaz. İki bacakta güçsüzlük ya da belirgin dengesizlikte yürüteç daha çok destek verir. Dört tekerlekli, oturaklı yürüteç öne kayabilir; üzerine yük vermek için ya da belirgin denge sorunu veya bunaması olanlar için uygun değildir. Seçimi bir hekim ya da fizyoterapistle yapın."),
    ("Yürüteçle merdiven çıkabilir miyim?", "Hayır; merdivende ve yürüyen merdivende kullanmayın. Merdiven gerekiyorsa trabzanla ve bir yardımcıyla nasıl çıkacağınızı fizyoterapistinizle çalışın."),
    ("Bastonumun bakımı nasıl yapılır?", "Ucundaki lastiğin tırtıkları aşınmışsa ya da lastik gevşekse değiştirin; eczane ve medikallerde bulunur. Ayar düğmesinin yerine tam oturduğunu, sapın oynamadığını düzenli kontrol edin."),
]
BT_SRC = [
    "Bradley SM, Hernandez CR. " + ext("https://www.aafp.org/pubs/afp/issues/2011/0815/p405.html", "Geriatric assistive devices") + ". Am Fam Physician. 2011;84(4):405–411.",
    "Cleveland Clinic. " + ext("https://my.clevelandclinic.org/health/articles/how-to-use-a-cane", "How to use a cane") + ". 19 Nisan 2024.",
]
BT_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Kendine iyi bak</p>
    <h1>Baston ve yürüteç: boyu doğru mu, hangi elde?</h1>
    <p class="lede">Çoğu baston çekmeceden çıkar ya da bir yakından kalır; boyu ayarlanmadan kullanılır. Oysa yanlış boy ya da yanlış el, desteği azaltır. Aşağıda iki ölçü ve bir seçimle bastonunuzu kendinize göre ayarlayın.</p>
    <p class="meta">Son güncelleme: 26 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>Bilek hizası</b><span>Kolunuz yanda sarkarken sapın geleceği yer</span></div>
        <div class="stat"><b>15–30°</b><span>Sapı tutarken dirseğin bükülme açısı</span></div>
        <div class="stat"><b>%70'e varan</b><span>Hasarlı, kusurlu ya da yanlış boyda bastonların bildirilen oranı</span></div>
        <div class="stat"><b>%30–50</b><span>Yardımcı aracını aldıktan kısa süre sonra bırakanlar</span></div>
      </div>
    </div>
  </section>

  <section id="olcu">
    <div class="wrap two">
      <div>
        <h2>Nasıl ölçülür?</h2>
        <ul class="dots">
          <li>Dışarıda giydiğiniz ayakkabıyı giyin, dik durun, kollarınızı yana bırakın</li>
          <li>Bir yakınınız bileğinizin kıvrım çizgisinden yere kadar olan uzaklığı ölçsün</li>
          <li>Bastonu yere dik koyup yerden sapın üstüne kadar ölçün</li>
          <li>İki sayı aynı olmalı; yürütecin sapı için de aynı ölçü geçerlidir</li>
        </ul>
        <p class="soft">Tek başınıza dengede duramıyorsanız ölçüyü yalnız yapmayın.</p>
      </div>
      <div>{BT_PIC}</div>
    </div>
  </section>

  <section id="ayar">
    <div class="wrap">
      <p class="eyebrow">Ayarınız</p>
      <h2>Bastonunuzu kendinize göre ayarlayın</h2>
      <div class="tk" id="bt">
        <h3>1. Hangi elde?</h3>
        <div class="tk-row" role="group" aria-label="Zayıf ya da ağrılı bacağınız" data-g="leg"><span>Zayıf ya da ağrılı bacağınız</span><button type="button" data-v="r" aria-pressed="false">Sağ</button><button type="button" data-v="l" aria-pressed="false">Sol</button><button type="button" data-v="b" aria-pressed="false">Belirgin fark yok</button></div>
        <div aria-live="polite">
          <p class="tk-out" data-l="r" hidden>Bastonu <strong>sol elinizde</strong> tutun; sağ bacağınızla birlikte öne götürün.</p>
          <p class="tk-out" data-l="l" hidden>Bastonu <strong>sağ elinizde</strong> tutun; sol bacağınızla birlikte öne götürün.</p>
          <p class="tk-out" data-l="b" hidden>Daha az kullandığınız elinizde tutabilirsiniz; böylece öbür eliniz kapı ve trabzan için boş kalır. İki bacağınız da zayıfsa baston yetmeyebilir, bir uzmana danışın.</p>
        </div>
        <h3>2. Boyu doğru mu?</h3>
        <div class="bt-f">
          <label for="bt-w"><span>Bilek kıvrımından yere (cm)</span><input id="bt-w" type="number" inputmode="decimal" min="40" max="120" step="0.5"></label>
          <label for="bt-c"><span>Bastonun ya da yürütecin şimdiki boyu (cm)</span><input id="bt-c" type="number" inputmode="decimal" min="40" max="120" step="0.5"></label>
        </div>
        <div aria-live="polite">
          <p class="soft" data-b="none">İki ölçüyü de girince sonuç burada çıkacak.</p>
          <p class="tk-out" data-b="bad" hidden>Bu sayılar alışılmadık görünüyor. Ölçüleri santimetre olarak ve ayakkabıyla yeniden alın.</p>
          <p class="tk-out" data-b="ok" hidden>Boyu uygun görünüyor. Sapı tutup dirseğinize bakın: hafifçe bükük ve omzunuz gevşekse ayar tamam.</p>
          <p class="tk-out" data-b="long" hidden>Yaklaşık <b class="bt-d"></b> cm uzun. Kısaltın; en yakın deliğe ayarlayıp düğmenin tam oturduğunu kontrol edin.</p>
          <p class="tk-out" data-b="short" hidden>Yaklaşık <b class="bt-d"></b> cm kısa. Uzatın; en yakın deliğe ayarlayıp düğmenin tam oturduğunu kontrol edin.</p>
        </div>
        <h3>3. Nasıl yürünür?</h3>
        <div class="tk-row" role="group" aria-label="Nerede?" data-g="how"><button type="button" data-v="flat" aria-pressed="true">Düz yolda</button><button type="button" data-v="up" aria-pressed="false">Merdiven çıkarken</button><button type="button" data-v="dn" aria-pressed="false">Merdiven inerken</button><button type="button" data-v="wk" aria-pressed="false">Yürüteçle</button></div>
        <ol class="bt-steps" data-h="flat"><li>Bastonu ve zayıf bacağınızı birlikte öne götürün</li><li>Basarken yükün bir kısmını bastona verin</li><li>Güçlü bacağınızla bastonun yanına ya da biraz önüne adım atın; önünüze bakın</li></ol>
        <ol class="bt-steps" data-h="up" hidden><li>Trabzan varsa boş elinizle tutun</li><li>Önce güçlü bacağınızla üst basamağa çıkın</li><li>Sonra baston ve zayıf bacağınız aynı basamağa gelsin</li></ol>
        <ol class="bt-steps" data-h="dn" hidden><li>Trabzan varsa boş elinizle tutun</li><li>Önce bastonu, sonra zayıf bacağınızı alt basamağa indirin</li><li>Güçlü bacağınızı yanına getirin</li></ol>
        <ol class="bt-steps" data-h="wk" hidden><li>Yürüteci bir adım kadar öne götürün, dört ayağı ya da tekerlekleri yere bassın</li><li>Önce zayıf, sonra güçlü bacağınızla yürütecin içine adım atın; çok uzağa itmeyin</li><li>Dönerken küçük adımlar atın, yürüteci yerden kaldırmayın. Merdivende kullanmayın</li></ol>
      </div>
      <p class="soft" style="margin-top:14px">Araç, yaklaşık 1,3 cm'ye kadar farkı uygun sayar; ayar delikleri çoğu zaman yaklaşık 2,5 cm aralıklı olduğu için daha ince ayar mümkün olmayabilir. Son kararı dirseğinizin hafif büküklüğüne bakarak verin. Kalça ya da diz ameliyatı, kırık veya inme sonrasında size öğretilen yöntem farklıysa ona uyun. Ölçüleriniz kaydedilmez.</p>
    </div>
  </section>

  <section id="uyari">
    <div class="wrap">
      <h2>Bir uzmana danışın</h2>
      <ul class="dots redflags">
        <li>Son bir yılda düştüyseniz ya da bastonla bile dengesizseniz</li>
        <li>Bastona kendi başınıza, nedeni bilinmeyen bir güçsüzlük ya da dengesizlik yüzünden başladıysanız</li>
        <li>El, bilek ya da omuz ağrısı bastonla başladıysa</li>
      </ul>
      <p class="soft"><strong>Yürüme güçlüğü ya da dengesizlik aniden başladıysa</strong>, özellikle yüzde kayma, kolda ya da bacakta güçsüzlük veya konuşma bozukluğuyla birlikteyse 112'yi arayın.</p>
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(BT_FAQ)}
      <p class="soft" style="margin-top:18px">Evdeki takılma noktaları için <a href="ev-guvenligi.html">ev güvenliği listesine</a>, düşme riskiniz için <a href="dusme-riski-testi.html">düşme riski testine</a> bakabilirsiniz.</p>
      {CTA_CARD("Baston ya da yürüteç ayarı ve güvenli yürüyüş", "baston ya da yürüteç ayarı ve yürüyüş")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(BT_SRC)}
    </div>
  </section>
</main>'''
BT_JS = """<script>
(function(){
  var box = document.getElementById('bt'); if (!box) return;
  var $ = function(i){ return document.getElementById(i); }, dec = document.documentElement.lang === 'tr' ? ',' : '.';
  function show(a, k){ box.querySelectorAll('[' + a + ']').forEach(function(p){ p.hidden = p.getAttribute(a) !== k; }); }
  function size(){
    var w = parseFloat($('bt-w').value), c = parseFloat($('bt-c').value);
    if (isNaN(w) || isNaN(c)) return show('data-b', 'none');
    if (w < 40 || w > 120 || c < 40 || c > 120) return show('data-b', 'bad');
    var d = Math.round((c - w) * 10) / 10;
    box.querySelectorAll('.bt-d').forEach(function(e){ e.textContent = String(Math.abs(d)).replace('.', dec); });
    show('data-b', Math.abs(d) <= 1.3 ? 'ok' : d > 0 ? 'long' : 'short');
  }
  box.querySelectorAll('[data-g] button').forEach(function(b){ b.addEventListener('click', function(){
    var g = b.parentNode.getAttribute('data-g');
    b.parentNode.querySelectorAll('button').forEach(function(x){ x.setAttribute('aria-pressed', x === b); });
    show(g === 'leg' ? 'data-l' : 'data-h', b.getAttribute('data-v')); }); });
  ['bt-w','bt-c'].forEach(function(i){ $(i).addEventListener('input', size); });
""" + OBS20 + """})();
</script>
"""
page("baston-yurutec-ayari.html", "Baston ve Yürüteç Ayarı",
     "Bastonunuzun boyu doğru mu, hangi elde tutmalısınız? İki ölçüyle ayarlayın; düz yolda, merdivende ve yürüteçle güvenli yürüme adımlarını görün.",
     "baston-yurutec-ayari.html", NECK_CSS + BT_CSS + FAB20, BT_BODY, BT_JS,
     seo_title="Baston Boyu Nasıl Ayarlanır, Hangi Elde Tutulur? | İhsan Eren",
     about={"@type": "Thing", "name": "Baston ve yürüteç kullanımı"}, faq_items=BT_FAQ)
