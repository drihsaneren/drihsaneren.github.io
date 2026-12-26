# -*- coding: utf-8 -*-
# Kendine iyi bak, 19. tur (26 Aralık 2026): Topuk kaldırma testi (1/sn vuruşla sayaç) + Ev güvenliği listesi (CDC Check for Safety, 16 madde).
# Betiklerde görünür metin yok; metinler .strings içinde.

# ------------------------------------------------------------------ 1 · TOPUK KALDIRMA TESTİ
# Karşılaştırma: Sleeswijk Visser 2025 (baskın bacak ortanca, 2,5–97,5 yüzdelik); 60+: Bohannon 2022 ortalama 11,8.
TK_CSS = """
  .tk{border:1px solid var(--line);border-radius:22px;padding:clamp(18px,3vw,30px);background:rgba(18,26,16,.45)}
  .tk-row{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 16px;align-items:center}
  .tk-row>span{flex:1 0 100%;color:var(--ink-soft);font-size:15px}
  .tk-row button{all:unset;box-sizing:border-box;cursor:pointer;padding:11px 18px;border-radius:999px;border:1px solid var(--line-strong);color:var(--ink-soft);font-size:16px}
  .tk-row button[aria-pressed="true"]{background:var(--foil);border-color:var(--foil);color:var(--ground);font-weight:600}
  .tk-row button:focus-visible,.tk-go:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
  .tk-dial{text-align:center;padding:12px 0 18px}
  .tk-n{font-family:var(--display);font-size:88px;line-height:1;color:var(--ink);font-variant-numeric:tabular-nums}
  .tk-cue{min-height:1.5em;color:var(--foil);font-size:20px;margin:8px auto 0;text-align:center}
  .tk-foot{width:120px;height:70px;display:block;margin:0 auto 8px;overflow:visible}
  .tk-foot g{transform-origin:92px 60px;transition:transform .8s ease-in-out}
  .tk-foot.up g{transform:rotate(24deg)}
  .tk-go{all:unset;box-sizing:border-box;cursor:pointer;display:block;margin:0 auto;padding:15px 34px;border-radius:999px;background:var(--foil);color:var(--ground);font-weight:600;font-size:18px}
  .tk-go.on{background:#c96b5a;color:#fff}
  .tk-res{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:0 0 14px}
  .tk-res div{border:1px solid var(--line);border-radius:14px;padding:14px;text-align:center;color:var(--muted);font-size:14px}
  .tk-res b{display:block;font-family:var(--display);font-weight:400;font-size:36px;color:var(--ink)}
  .tk-out{padding:14px 18px;border-left:3px solid var(--sage);background:rgba(143,164,118,.1);border-radius:0 12px 12px 0;color:var(--ink);margin:0 0 12px}
  .tk [hidden]{display:none!important}
  body.t19-on #fab{opacity:0;visibility:hidden;pointer-events:none}
  @media (prefers-reduced-motion:reduce){.tk-foot g{transition:none}}
"""

TK_FAQ = [
    ("Sayım düşük çıktı, ne anlama gelir?", "Tek başına bir hastalık göstermez. Yorgunluk, ayakkabı, kilo ve hareketlilik düzeyi sonucu etkiler. Birkaç gün sonra aynı koşullarda yineleyin. Sayınız sürekli düşükse ya da tek ayak ucunda hiç yükselemiyorsanız bir hekime ya da fizyoterapiste danışın."),
    ("İki bacağım farklı çıktı, normal mi?", "Küçük farklar olağandır; test tekrarlandığında aynı bacakta bile birkaç tekrar oynayabilir. Yaklaşık 500 kişilik bir araştırmada baskın olan ve olmayan bacak arasında anlamlı fark bulunmadı. Belirgin ve yineleyen bir fark varsa, özellikle o bacakta ağrı ya da eski bir yaralanma da varsa değerlendirme iyi olur."),
    ("Neden herkes için tek bir hedef sayı yok?", "Çünkü araştırmalar testi farklı yaptı: bazıları eğimli yüzey kullandı, bazıları düz zemin; tempo ve destek de değişti. 60 yaş üstünde veriler çok az (216 kişi) ve çalışmalar arasında büyük farklar var. En yararlı karşılaştırma kendi önceki sonucunuzladır."),
    ("Baldırımı nasıl güçlendirebilirim?", "Tezgâha tutunup iki ayakla topuk kaldırarak başlayabilirsiniz; kolaylaştıkça ağırlığı tek bacağa kaydırın. Aşil tendonunuzda ağrı varsa önce <a href=\"asil-tendinopatisi.html\">Aşil tendinopatisi</a> rehberine bakın."),
]

TK_SRC = [
    "Sleeswijk Visser TSO, O'Neill S, Hébert-Losier K, Eygendaal D, de Vos RJ. " + ext("https://researchcommons.waikato.ac.nz/server/api/core/bitstreams/d9c358fe-a056-4e3a-8868-20d71acd84d9/content", "Normative values for calf muscle strength-endurance in the general population assessed with the Calf Raise Application: a large international cross-sectional study") + ". Braz J Phys Ther. 2025;29:101188.",
    "Bohannon RW. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC9246404", "The heel-raise test for ankle plantarflexor strength: a scoping review and meta-analysis of studies providing norms") + ". J Phys Ther Sci. 2022;34(7):528–531.",
    "Hébert-Losier K, Wessman C, Alricsson M, Svantesson U. " + ext("https://pubmed.ncbi.nlm.nih.gov/28886865/", "Updated reliability and normative values for the standing heel-rise test in healthy adults") + ". Physiotherapy. 2017;103(4):446–452.",
]

TK_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Kendine iyi bak</p>
    <h1>Topuk kaldırma testi: baldırınız ne kadar dayanıklı?</h1>
    <p class="lede">Yürürken, merdiven çıkarken ve koşarken sizi öne iten başlıca kaslardan biri baldırınızdır. Tek ayak ucunda kaç kez yükselebildiğiniz, bu kasın gücü ve dayanıklılığı hakkında fikir verir. Aşağıdaki sayaç tempoyu tutar ve sayar; siz yalnızca yükselip inin.</p>
    <p class="meta">Son güncelleme: 26 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>24</b><span>Kadınlarda ortanca tekrar (baskın bacak; çoğu kişi 13–43 arasında)</span></div>
        <div class="stat"><b>26</b><span>Erkeklerde ortanca tekrar (baskın bacak; çoğu kişi 14–53 arasında)</span></div>
        <div class="stat"><b>~12</b><span>60 yaş üstünde ortalama tekrar; yalnızca 216 kişinin verisi</span></div>
        <div class="stat"><b>2 saniye</b><span>Bir tekrar: 1 saniyede yüksel, 1 saniyede in</span></div>
      </div>
    </div>
  </section>

  <section id="once">
    <div class="wrap two">
      <div>
        <h2>Hazırlık</h2>
        <ul class="dots">
          <li>Duvara dönük, çıplak ayakla, kaymayan düz bir zeminde durun</li>
          <li>Parmak uçlarınızla duvara hafifçe dokunun; yük vermeyin</li>
          <li>Önce iki ayakla 10 kez yükselip inerek ısının</li>
          <li>Sonra tek ayak üzerinde durun, diziniz düz kalsın</li>
        </ul>
      </div>
      <div>
        <h2>Şu durumlarda yapmayın</h2>
        <ul class="dots redflags">
          <li>Aşil tendonunuzda ya da baldırınızda yeni yaralanma veya ameliyat varsa</li>
          <li>Tek baldırınızda şişlik, sıcaklık ve ağrı varsa (damarda pıhtı olabilir; aynı gün hekime başvurun; nefes darlığı ya da göğüs ağrısı da varsa 112'yi arayın)</li>
          <li>Tek ayak üzerinde güvenle duramıyorsanız</li>
          <li>Hekiminiz ayağınıza yük vermenizi sınırladıysa</li>
        </ul>
      </div>
    </div>
  </section>

  <section id="test">
    <div class="wrap">
      <p class="eyebrow">Test</p>
      <h2>Bacağınızı seçin ve başlayın</h2>
      <div class="tk" id="tk">
        <div class="tk-row" role="group" aria-label="Hangi bacak?" data-g="leg"><span>Hangi bacak?</span><button type="button" data-v="r" aria-pressed="true">Sağ</button><button type="button" data-v="l" aria-pressed="false">Sol</button></div>
        <div class="tk-dial">
          <svg class="tk-foot" id="tk-foot" viewBox="0 0 120 70" aria-hidden="true"><path d="M4 66 H116" stroke="rgba(236,229,207,.35)" stroke-width="3" stroke-linecap="round"/><g><path d="M34 6 V40 L26 60 H92 C88 50 62 48 48 38" fill="none" stroke="#8fa476" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></g><path d="M92 60 H108" stroke="#d8b25e" stroke-width="8" stroke-linecap="round"/></svg>
          <div class="tk-n" id="tk-n">0</div>
          <p class="tk-cue" id="tk-cue" aria-live="polite">Hazır olunca başlayın</p>
        </div>
        <button type="button" class="tk-go" id="tk-go">Başla</button>
        <p class="soft" style="margin:16px 0">Şu durumlarda “Durdum”a basın: topuğunuzu artık kaldıramıyorsanız, tempoyu kaçırdıysanız, diziniz bükülüyorsa ya da duvara yaslanmanız gerekiyorsa. Ağrı ya da baş dönmesi olursa hemen bırakın; göğüs ağrısı ya da nefes darlığı olursa 112'yi arayın. Sayaç hareketinizi görmez, süreyi sayar: telefonu elinizin altında tutun ya da düğmeye bir yakınınız bassın. İki bacak arasında 2 dakika dinlenin.</p>
        <div class="tk-row" role="group" aria-label="Ses" data-g="snd"><button type="button" data-v="1" aria-pressed="false">Sesli tempo</button></div>
        <div class="tk-res"><div>Sağ<b id="tk-r">–</b></div><div>Sol<b id="tk-l">–</b></div></div>
        <div id="tk-cmp" hidden>
          <div class="tk-row" role="group" aria-label="Yaşınız" data-g="age"><span>Karşılaştırmak için seçin</span><button type="button" data-v="y" aria-pressed="true">60 yaş altı</button><button type="button" data-v="o" aria-pressed="false">60 yaş ve üzeri</button></div>
          <div class="tk-row" role="group" aria-label="Cinsiyet" data-g="sex"><button type="button" data-v="f" aria-pressed="true">Kadın</button><button type="button" data-v="m" aria-pressed="false">Erkek</button></div>
          <div aria-live="polite">
            <p class="tk-out" data-o="lo" hidden>En iyi sonucunuz <b class="tk-b"></b> tekrar. Araştırmaya katılanların çoğu bunun üzerindeydi (<span class="tk-rg"></span>). Birkaç gün sonra yineleyin; sonuç yine düşükse bir uzmana danışmanız iyi olur.</p>
            <p class="tk-out" data-o="in" hidden>En iyi sonucunuz <b class="tk-b"></b> tekrar. Araştırmaya katılanların çoğunun bulunduğu aralıktasınız (<span class="tk-rg"></span>).</p>
            <p class="tk-out" data-o="hi" hidden>En iyi sonucunuz <b class="tk-b"></b> tekrar. Araştırmaya katılanların çoğundan yüksek (<span class="tk-rg"></span>).</p>
            <p class="tk-out" data-o="old" hidden>En iyi sonucunuz <b class="tk-b"></b> tekrar. 60 yaş üstünde yapılan üç çalışmanın ortalaması yaklaşık 12 tekrardı, ama çalışmalar birbirinden çok farklıydı. Bu sayıyı hedef değil, kendi başlangıç noktanız olarak görün.</p>
            <p class="tk-out" data-o="diff" hidden>İki bacağınız arasında <b id="tk-d"></b> tekrar fark var. Aynı kişide test yinelendiğinde de birkaç tekrarlık oynama görülebilir; o bacakta ağrı varsa yine de danışın.</p>
            <p class="tk-out" data-o="big" hidden>İki bacağınız arasında <b class="tk-d2"></b> tekrar fark var. Bu, testin olağan oynamasından (yaklaşık 6 tekrar) büyük. Birkaç gün sonra yineleyin; sürüyorsa bir hekime ya da fizyoterapiste danışın.</p>
          </div>
        </div>
      </div>
      <p class="soft" style="margin-top:14px">Araştırmada test, 10 derece eğimli bir yüzeyde ve çoğu spor yapan, ortanca yaşı 30 olan (18–81 yaş) kişilerle yapıldı. Evde düz zeminde yaptığınız için karşılaştırma yaklaşıktır. Bu araç tanı koymaz; sonuçlar kaydedilmez.</p>
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(TK_FAQ)}
      <p class="soft" style="margin-top:18px">Bacak gücünüzün başka bir ölçüsü için <a href="sandalye-testi.html">30 saniye sandalye testi</a>, dengeniz için <a href="denge-testi.html">denge testi</a> sayfasına bakabilirsiniz.</p>
      {CTA_CARD("Baldır gücünüz ve yürüyüşünüz", "baldır güçsüzlüğü ve yürüyüş değerlendirmesi")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(TK_SRC)}
    </div>
  </section>
</main>
<div id="tk-s" hidden><span data-k="ready">Hazırlanın</span><span data-k="up">Yüksel</span><span data-k="down">İn</span><span data-k="stop">Durdum</span><span data-k="start">Başla</span><span data-k="done">2 dakika dinlenip öbür bacağa geçebilirsiniz.</span><span data-k="both">İki bacak da tamam.</span><span data-k="none">Tekrar sayılmadı. Hazır olunca yeniden başlayın.</span></div>'''

TK_JS = """<script>
(function(){
  var box = document.getElementById('tk'); if (!box) return;
  var S = {}; document.querySelectorAll('#tk-s [data-k]').forEach(function(e){ S[e.getAttribute('data-k')] = e.textContent; });
  var $ = function(i){ return document.getElementById(i); };
  var st = {leg:'r', age:'y', sex:'f', snd:false}, res = {r:null, l:null}, run = false, t0 = 0, tm = 0, last = -1, n = 0, ac = null, wl = null;
  var LEAD = 3, NORM = {f:[13,43], m:[14,53]};
  function beep(f){ if (!st.snd || !ac) return; var o = ac.createOscillator(), g = ac.createGain(); o.frequency.value = f; g.gain.setValueAtTime(.15, ac.currentTime); g.gain.exponentialRampToValueAtTime(.001, ac.currentTime + .12); o.connect(g); g.connect(ac.destination); o.start(); o.stop(ac.currentTime + .13); }
  function audio(){ if (st.snd && !ac) { var C = window.AudioContext || window.webkitAudioContext; if (C) ac = new C(); } if (ac && ac.state === 'suspended') ac.resume(); }
  function tick(){
    var s = Math.floor((performance.now() - t0) / 1000);
    if (s === last) return; last = s;
    if (s < LEAD) { $('tk-cue').textContent = S.ready + ' ' + (LEAD - s); beep(440); return; }
    var b = s - LEAD, up = b % 2 === 0; n = Math.floor(b / 2);
    $('tk-n').textContent = n; $('tk-foot').classList.toggle('up', up);
    $('tk-cue').textContent = up ? S.up : S.down; beep(up ? 880 : 587);
  }
  function lock(on){ if (on && navigator.wakeLock) navigator.wakeLock.request('screen').then(function(w){ if (run) wl = w; else w.release(); }).catch(function(){}); if (!on && wl) { wl.release(); wl = null; } }
  function draw(){
    $('tk-r').textContent = res.r === null ? '\\u2013' : res.r; $('tk-l').textContent = res.l === null ? '\\u2013' : res.l;
    var any = res.r !== null || res.l !== null; $('tk-cmp').hidden = !any; if (!any) return;
    var best = Math.max(res.r || 0, res.l || 0), rg = NORM[st.sex];
    var k = st.age === 'o' ? 'old' : best < rg[0] ? 'lo' : best > rg[1] ? 'hi' : 'in';
    var both = res.r !== null && res.l !== null, d = both ? Math.abs(res.r - res.l) : 0;
    box.querySelectorAll('[data-o]').forEach(function(p){ var o = p.getAttribute('data-o'); p.hidden = o === 'diff' ? !(d > 0 && d < 7) : o === 'big' ? d < 7 : o !== k; });
    box.querySelectorAll('.tk-b').forEach(function(e){ e.textContent = best; });
    box.querySelectorAll('.tk-rg').forEach(function(e){ e.textContent = rg[0] + '\\u2013' + rg[1]; });
    $('tk-d').textContent = d; box.querySelector('.tk-d2').textContent = d;
    box.querySelector('[data-g=sex]').hidden = st.age === 'o';
  }
  function stop(save){
    run = false; clearInterval(tm); lock(false); $('tk-foot').classList.remove('up');
    $('tk-go').textContent = S.start; $('tk-go').classList.remove('on');
    if (!save || last < LEAD) { n = 0; $('tk-n').textContent = '0'; $('tk-cue').textContent = S.none; return; }
    res[st.leg] = n; $('tk-cue').textContent = res.r !== null && res.l !== null ? S.both : S.done; draw();
  }
  $('tk-go').addEventListener('click', function(){
    if (run) { stop(true); return; }
    audio(); run = true; n = 0; last = -1; t0 = performance.now(); $('tk-n').textContent = '0';
    this.textContent = S.stop; this.classList.add('on'); lock(true); tick(); tm = setInterval(tick, 60);
  });
  document.addEventListener('visibilitychange', function(){ if (document.hidden && run) stop(false); });
  box.querySelectorAll('[data-g] button').forEach(function(b){ b.addEventListener('click', function(){
    var g = b.parentNode.getAttribute('data-g'), v = b.getAttribute('data-v');
    if (g === 'snd') { st.snd = !st.snd; b.setAttribute('aria-pressed', st.snd); audio(); return; }
    if (g === 'leg' && run) return;
    st[g] = v; b.parentNode.querySelectorAll('button').forEach(function(x){ x.setAttribute('aria-pressed', x === b); }); draw();
  }); });
  if ('IntersectionObserver' in window) new IntersectionObserver(function(e){ document.body.classList.toggle('t19-on', e[e.length - 1].isIntersecting); }, {rootMargin:'-25% 0px -10% 0px'}).observe(box);
})();
</script>
"""

page("topuk-kaldirma-testi.html", "Topuk Kaldırma Testi",
     "Tek ayak ucunda kaç kez yükselebiliyorsunuz? Tempolu sayaçla baldır gücünüzü evde ölçün, iki bacağınızı ve araştırma değerlerini karşılaştırın.",
     "topuk-kaldirma-testi.html", NECK_CSS + TK_CSS, TK_BODY, TK_JS,
     seo_title="Topuk Kaldırma Testi: Baldır Gücünüzü Ölçün | İhsan Eren",
     about={"@type": "Thing", "name": "Baldır kası gücü ve dayanıklılığı"}, faq_items=TK_FAQ)

# ------------------------------------------------------------------ 2 · EV GÜVENLİĞİ LİSTESİ (CDC STEADI "Check for Safety")
EG_CSS = """
  .eg h3{margin:26px 0 8px;color:var(--ink)}
  .eg h3:first-child{margin-top:0}
  .eg ul{list-style:none;margin:0;padding:0;display:grid;gap:10px}
  .eg li{border:1px solid var(--line);border-radius:16px;padding:14px 16px;background:rgba(18,26,16,.45)}
  .eg .q{display:flex;gap:14px;justify-content:space-between;align-items:center;color:var(--ink);margin:0}
  .eg .seg{display:flex;gap:6px;flex:none}
  .eg .seg button{all:unset;box-sizing:border-box;cursor:pointer;min-width:60px;text-align:center;padding:9px 12px;border-radius:999px;border:1px solid var(--line-strong);color:var(--ink-soft);font-size:15px}
  .eg .seg button[aria-pressed="true"]{background:var(--foil);border-color:var(--foil);color:var(--ground);font-weight:600}
  .eg .seg button:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
  .eg .fix{margin:10px 0 0;padding:10px 14px;border-left:3px solid var(--foil);background:rgba(216,178,94,.1);border-radius:0 10px 10px 0;color:var(--ink)}
  .eg-sum{margin-top:24px;padding:20px;border:1px solid var(--foil);border-radius:20px;background:rgba(18,26,16,.6)}
  .eg-bar{height:10px;border-radius:8px;background:rgba(236,229,207,.14);overflow:hidden;margin:0 0 12px}
  .eg-bar i{display:block;height:100%;width:0;background:#d8b25e;transition:width .3s}
  .eg-sum ol{margin:10px 0 16px;padding-left:22px;color:var(--ink)}
  .eg-sum li{border:0;background:none;padding:4px 0}
  .eg [hidden]{display:none!important}
  body.t19-on #fab{opacity:0;visibility:hidden;pointer-events:none}
  @media (max-width:560px){.eg .q{flex-direction:column;align-items:flex-start}}
"""
EG = [
 ("Yerler", [
  ("Odalarda yürürken eşyaların çevresinden dolaşmanız gerekiyor mu?", "Eşyaların yerini değiştirtin; yürüdüğünüz yol açık olsun."),
  ("Yerde küçük halı ya da kilim var mı?", "Küçük halıları kaldırın ya da altlarına çift taraflı bant veya kaydırmaz altlık koyun."),
  ("Yerde ayakkabı, kitap, gazete gibi eşyalar duruyor mu?", "Yerdeki eşyaları toplayın, yerleri boş tutun."),
  ("Kabloların üzerinden geçmeniz gerekiyor mu?", "Kabloları toplayıp duvar kenarına sabitleyin; gerekirse elektrikçiye yeni bir priz taktırın."),
 ]),
 ("Mutfak", [
  ("Sık kullandığınız eşyalar yüksek raflarda mı?", "Sık kullandığınız eşyaları bel hizasındaki raflara indirin."),
  ("Kullandığınız basamaklı tabure sallanıyor mu?", "Tutunma çubuğu olan sağlam bir tabure alın. Sandalyeyi asla basamak olarak kullanmayın."),
 ]),
 ("Yatak odası", [
  ("Yatağın yanındaki lambaya uzanmak zor mu?", "Yatağın yanındaki lambayı yatarken kolayca uzanabileceğiniz bir yere koyun."),
  ("Yataktan tuvalete giden yol karanlık mı?", "Yataktan tuvalete giden yola gece lambası takın; hava kararınca kendiliğinden yananları da var."),
 ]),
 ("Banyo ve tuvalet", [
  ("Küvetin ya da duşun zemini kaygan mı?", "Küvete ya da duşa kaydırmaz paspas veya yapışkanlı kaydırmaz şerit koyun."),
  ("Küvete girip çıkarken ya da tuvaletten kalkarken desteğe ihtiyaç duyuyor musunuz?", "Küvetin içine ve yanına, tuvaletin yanına tutunma barı taktırın. Havluluk ve lavaboya yüklenmeyin."),
 ]),
 ("Merdivenler", [
  ("Basamaklarda eşya duruyor mu?", "Basamaklardaki her şeyi kaldırın."),
  ("Kırık ya da düzgün olmayan basamak var mı?", "Kırık ya da düzgün olmayan basamakları onartın."),
  ("Merdivenin altında ya da üstünde ışık veya düğme eksik mi?", "Elektrikçiye merdivenin iki ucuna da ışık ve düğme taktırın."),
  ("Merdiven ampulü yanmış mı?", "Yanmış merdiven ampulünü bir yakınınıza değiştirtin."),
  ("Basamaktaki halı gevşek ya da yırtık mı?", "Merdiven halısını her basamağa sıkıca sabitletin ya da kaldırıp kaydırmaz şerit yapıştırın."),
  ("Trabzan yok mu, gevşek ya da kırık mı, yalnız bir yanda mı?", "Trabzan taktırın ya da onartın; iki yanda da merdiven boyunca uzanan trabzan olsun."),
 ]),
]
EG_LIST = "".join(f'<h3>{r}</h3><ul>' + "".join(
    f'<li data-i><div class="q"><span>{q}</span><div class="seg" role="group" aria-label="{q}"><button type="button" data-v="1" aria-pressed="false">Evet</button><button type="button" data-v="0" aria-pressed="false">Hayır</button></div></div><p class="fix" hidden>{f}</p></li>'
    for q, f in it) + '</ul>' for r, it in EG)
EG_N = sum(len(i) for _, i in EG)

EG_FAQ = [
    ("Ev düzenlemesi düşmeleri gerçekten azaltır mı?", "2023 tarihli Cochrane derlemesine göre evdeki tehlikeleri azaltan programlar düşme sıklığını muhtemelen %26 azaltıyor (12 çalışma, 5.293 kişi). Azalma, düşme riski yüksek kişilerden kaynaklanıyor: onlarda %38. Riske göre seçilmemiş kişilerde ise düşme sıklığı azalmadı (6 çalışma, 3.780 kişi). Bu programları çoğunlukla ergoterapist gibi uzmanlar eve gelerek uyguladı; bir listeyi kendi başınıza doldurmanın aynı sonucu verdiği gösterilmedi."),
    ("Kimler daha çok yarar görür?", "Son bir yılda düşmüş, yakın zamanda hastanede yatmış ya da giyinme ve yıkanma gibi günlük işlerde desteğe ihtiyaç duyan kişiler. Bu durumdaysanız evinizi bir uzmanla birlikte gözden geçirmeniz daha yararlı olabilir."),
    ("Evim güvenli, başka ne yapabilirim?", "Güç ve denge egzersizi, ilaçlarınızın ve görmenizin gözden geçirilmesi, uygun ayakkabı. <a href=\"dusme-onleme.html\">Düşmeleri önleme</a> rehberimizde ayrıntılarını bulabilirsiniz."),
    ("Kiracıyım, duvara bar taktıramıyorum. Ne yapabilirim?", "Halıları kaldırmak, kabloları toplamak, gece lambası ve kaydırmaz paspas gibi değişiklikler duvara dokunmadan yapılabilir. Tutunma barına ihtiyacınız varsa ev sahibinizle konuşun."),
]
EG_SRC = [
    "Centers for Disease Control and Prevention. " + ext("https://www.cdc.gov/steadi/pdf/steadi_checkforsafety_brochure-print.pdf", "Check for Safety: a home fall prevention checklist for older adults") + ". STEADI. 2017.",
    "Clemson L, Stark S, Pighills AC, et al. " + ext("https://www.cochrane.org/CD013258/MUSKINJ_do-changes-home-prevent-falls-older-people", "Environmental interventions for preventing falls in older people living in the community") + ". Cochrane Database Syst Rev. 2023;(3):CD013258.",
]

EG_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Kendine iyi bak</p>
    <h1>Ev güvenliği listesi: düşmeye karşı {EG_N} soru</h1>
    <p class="lede">65 yaş ve üzerindekilerin yaklaşık üçte biri her yıl düşüyor ve düşmelerin çoğu evde oluyor. İyi haber: pek çok tehlike birkaç dakikada düzeltilebilir. Kendi evinizi ya da anne babanızın evini oda oda dolaşın, soruları yanıtlayın; yapılacaklar listeniz kendiliğinden çıksın.</p>
    <p class="meta">Son güncelleme: 26 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>3'te 1</b><span>65 yaş ve üzerinde her yıl düşenlerin yaklaşık oranı</span></div>
        <div class="stat"><b>%26</b><span>Tehlikeleri azaltan programlarda tüm çalışmaların ortalama azalması; riski yüksek olmayanlarda azalma gösterilmedi</span></div>
        <div class="stat"><b>%38</b><span>Düşme riski yüksek kişilerde aynı programlarla azalma</span></div>
        <div class="stat"><b>{EG_N} soru</b><span>ABD Hastalık Kontrol ve Önleme Merkezleri'nin (CDC) listesinden</span></div>
      </div>
    </div>
  </section>

  <section id="liste">
    <div class="wrap">
      <p class="eyebrow">Liste</p>
      <h2>Evinizi oda oda gözden geçirin</h2>
      <p class="soft">“Evet” dediğiniz her soru, düzeltilecek bir şey olduğunu gösterir. Merdiven ya da tabureye çıkmayı gerektiren işleri kendiniz yapmayın, yardım isteyin.</p>
      <div class="eg" id="eg">
        {EG_LIST}
        <div class="eg-sum">
          <div class="eg-bar" aria-hidden="true"><i id="eg-i"></i></div>
          <p class="soft"><b id="eg-a">0</b> / {EG_N} soru yanıtlandı</p>
          <div aria-live="polite">
            <p id="eg-ok" hidden>Listedeki soruların hiçbirinde düzeltilecek bir şey çıkmadı. Düzeni korumak için listeyi arada bir yineleyebilirsiniz.</p>
            <div id="eg-do" hidden>
              <p><strong>Yapılacaklar: <span id="eg-c"></span></strong></p>
              <ol id="eg-l"></ol>
              <a class="cta" id="eg-wa" href="#" target="_blank" rel="noopener">Listeyi WhatsApp'tan bir yakınıma gönder</a>
            </div>
          </div>
        </div>
      </div>
      <p class="soft" style="margin-top:14px">Yanıtlarınız kaydedilmez; sayfayı kapatınca silinir. Liste bilgilendirme amaçlıdır, düşme riskinizi ölçmez. Kendi riskiniz için <a href="dusme-riski-testi.html">düşme riski testine</a> bakabilirsiniz.</p>
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(EG_FAQ)}
      <p class="soft" style="margin-top:18px">Düşerseniz ne yapacağınızı önceden bilmek de önemlidir: <a href="dustukten-sonra-kalkma.html">düştükten sonra yerden kalkma</a>.</p>
    </div>
  </section>

  <section id="uyari">
    <div class="wrap">
      <h2>Ne zaman hekime başvurmalı?</h2>
      <p class="soft"><strong>Düştükten sonra hemen 112'yi arayın:</strong></p>
      <ul class="dots redflags">
        <li>Başınızı çarptıysanız ve bilinç kaybı, kusma, uyku hâli ya da şiddetli baş ağrısı varsa</li>
        <li>Kan sulandırıcı kullanıyor ve başınızı çarptıysanız</li>
        <li>Kalkamıyor, ayağınıza basamıyor ya da kalçanızda şiddetli ağrı duyuyorsanız</li>
        <li>Bayılarak düştüyseniz ya da göğüs ağrısı, konuşma bozukluğu veya bir yanınızda güçsüzlük varsa</li>
        <li>Boynunuzda ya da sırtınızda şiddetli ağrı, kol veya bacaklarınızda uyuşma varsa (kımıldamadan bekleyin)</li>
      </ul>
      <p class="soft"><strong>Hekiminizle konuşun:</strong> son bir yılda düştüyseniz, düşmekten korktuğunuz için daha az hareket ediyorsanız ya da ayağa kalkınca başınız dönüyorsa.</p>
      {CTA_CARD("Ev düzeniniz, dengeniz ve bacak gücünüz", "düşmeyi önleme, ev düzeni ve denge değerlendirmesi")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(EG_SRC)}
    </div>
  </section>
</main>
<p id="eg-h" hidden>Evde düşmeyi önlemek için yapılacaklar:</p>'''

EG_JS = """<script>
(function(){
  var box = document.getElementById('eg'); if (!box) return;
  var its = [].slice.call(box.querySelectorAll('[data-i]')), $ = function(i){ return document.getElementById(i); };
  function draw(){
    var a = 0, todo = [];
    its.forEach(function(li){ var v = li.getAttribute('data-a'); if (v !== null) a++; var f = li.querySelector('.fix'); f.hidden = v !== '1'; if (v === '1') todo.push(f.textContent); });
    $('eg-a').textContent = a; $('eg-i').style.width = (100 * a / its.length) + '%';
    $('eg-ok').hidden = !(a === its.length && !todo.length); $('eg-do').hidden = !todo.length; $('eg-c').textContent = todo.length;
    var l = $('eg-l'); l.innerHTML = ''; todo.forEach(function(t){ var e = document.createElement('li'); e.textContent = t; l.appendChild(e); });
    $('eg-wa').href = 'https://wa.me/?text=' + encodeURIComponent($('eg-h').textContent + '\\n' + todo.map(function(t){ return '\\u2022 ' + t; }).join('\\n') + '\\n' + location.href.split('#')[0]);
  }
  its.forEach(function(li){ li.querySelectorAll('button').forEach(function(b){ b.addEventListener('click', function(){
    li.setAttribute('data-a', b.getAttribute('data-v')); li.querySelectorAll('button').forEach(function(x){ x.setAttribute('aria-pressed', x === b); }); draw(); }); }); });
  draw();
  if ('IntersectionObserver' in window) new IntersectionObserver(function(e){ document.body.classList.toggle('t19-on', e[e.length - 1].isIntersecting); }, {rootMargin:'-25% 0px -10% 0px'}).observe(box);
})();
</script>
"""

page("ev-guvenligi.html", "Ev Güvenliği Listesi",
     "Evde düşmeyi önlemek için oda oda 16 soru: halı, kablo, ışık, banyo, merdiven. Yanıtlayın, yapılacaklar listeniz çıksın, yakınınıza gönderin.",
     "ev-guvenligi.html", NECK_CSS + EG_CSS, EG_BODY, EG_JS,
     seo_title="Ev Güvenliği Listesi: Düşmeye Karşı 16 Soru | İhsan Eren",
     about={"@type": "Thing", "name": "Evde düşmeleri önleme"}, faq_items=EG_FAQ)
