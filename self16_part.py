# -*- coding: utf-8 -*-
# Kendine iyi bak, 16. tur (6 Aralık 2026): Kışın güvenle hareket — buzda penguen yürüyüşü, kar küreme ve kalp, soğukta egzersiz.
# Etkileşim: "Bugün ne yapacaksınız?" seçici + işaretlenebilir hazırlık listesi (betikte görünür metin yok; tüm metin HTML'de).

KIS_CSS = """
  .kis{border:1px solid var(--line);border-radius:22px;padding:clamp(18px,3vw,30px);background:rgba(18,26,16,.45)}
  .kis-q{font-family:var(--display);font-size:clamp(22px,2.6vw,28px);line-height:1.3;margin:4px 0 14px;color:var(--ink)}
  .kis-pick{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 18px}
  .kis-pick button{all:unset;cursor:pointer;display:flex;align-items:center;gap:10px;padding:10px 16px;border-radius:14px;border:1px solid var(--line-strong);color:var(--ink-soft);font-size:15.5px;line-height:1.3}
  .kis-pick button svg{width:28px;height:28px;flex:none}
  .kis-pick button:hover{border-color:var(--foil);color:var(--ink)}
  .kis-pick button[aria-pressed="true"]{background:var(--foil);border-color:var(--foil);color:var(--ground);font-weight:600}
  .kis-pick button:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
  .kis-list{list-style:none;margin:0;padding:0;display:grid;gap:8px}
  .kis-list li label{display:grid;grid-template-columns:26px minmax(0,1fr);gap:12px;align-items:start;padding:12px 14px;border:1px solid var(--line);border-radius:12px;cursor:pointer;color:var(--ink);font-size:16px;line-height:1.45}
  .kis-list li label:hover{border-color:var(--line-strong)}
  .kis-list input{appearance:none;-webkit-appearance:none;width:22px;height:22px;margin:1px 0 0;border:2px solid var(--line-strong);border-radius:7px;display:grid;place-content:center;cursor:pointer}
  .kis-list input::after{content:"";width:11px;height:6px;border:solid var(--ground);border-width:0 0 2.5px 2.5px;transform:rotate(-45deg) translate(1px,-1px);opacity:0}
  .kis-list input:checked{background:var(--foil);border-color:var(--foil)}
  .kis-list input:checked::after{opacity:1}
  .kis-list input:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
  .kis-list li label:has(input:checked){border-color:rgba(216,178,94,.5);background:rgba(216,178,94,.06)}
  .kis-bar{height:6px;border-radius:999px;background:rgba(236,229,207,.12);margin:16px 0 10px;overflow:hidden}
  .kis-bar i{display:block;height:100%;width:0;background:var(--foil);border-radius:999px;transition:width .3s ease}
  @media (prefers-reduced-motion:reduce){.kis-bar i{transition:none}}
  .kis-ok{margin:6px 0 0;padding:12px 16px;border-left:3px solid var(--sage);background:rgba(143,164,118,.1);border-radius:0 12px 12px 0;color:var(--ink)}
  .kis-figs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;max-width:560px;margin:8px 0 0}
  .kis-figs figure{margin:0;border:1px solid var(--line);border-radius:14px;padding:10px 10px 12px;text-align:center}
  .kis-figs figure.no{opacity:.75}
  .kis-figs figure svg{width:100%;max-width:170px;height:auto;display:block;margin:0 auto}
  .kis-figs .an figcaption{position:static;width:auto;height:auto;overflow:visible;clip:auto;font-size:14px;line-height:1.4;color:#33443a;margin-top:6px}
  .kis-figs .bad{color:#a5473a;font-weight:700}.kis-figs .good{color:#2A6F6B;font-weight:700}
"""

_ICE = '<path d="M6 113 H114" stroke="#8fb3c4" stroke-width="3" stroke-linecap="round"/><path d="M16 117 H34 M52 117 H66 M84 117 H102" stroke="#8fb3c4" stroke-width="1.6" stroke-linecap="round" opacity=".6"/>'
KIS_FIG_NO = fig(_ICE +
    '<circle class="hd" cx="58" cy="20" r="8"/>'
    '<path class="fig" d="M58 30 L56 70"/>'
    '<path class="fig" d="M57 40 L54 56 L60 62"/>'
    '<path class="fig hl" d="M56 70 L72 90 L84 110 M56 70 L46 90 L34 108"/>'
    '<path d="M84 110 L90 104" stroke="#c96b5a" stroke-width="3" stroke-linecap="round"/>', '<span class="bad">Kaygan zeminde riskli:</span> uzun adım, topuktan basma, eller cepte', h=122).replace('<figure class="an">', '<figure class="an no">', 1)
KIS_FIG_OK = fig(_ICE +
    f'<g>{anim_t("-2.5 0;2.5 0;-2.5 0", dur="1.6s")}'
    '<circle class="hd" cx="60" cy="22" r="8"/>'
    '<path class="fig" d="M60 32 V72"/>'
    '<path class="fig hl" d="M60 42 L40 54 L28 52 M60 42 L80 54 L92 52"/>'
    '<path class="fig" d="M60 72 L50 90 L48 110 M60 72 L70 90 L72 110"/>'
    '<path class="fig" d="M48 110 L38 108 M72 110 L82 108"/></g>', '<span class="good">Daha güvenli:</span> kısa adım, düz taban, kollar yanda', h=122)

_I_WALK = '<svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="6" r="3.2" fill="currentColor"/><path d="M16 10v9M16 13l-6 4M16 13l6 4M16 19l-4 8M16 19l4 8" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" fill="none"/><path d="M4 29h24" stroke="#8fb3c4" stroke-width="2" stroke-linecap="round"/></svg>'
_I_SHOVEL = '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M8 4l12 16" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/><path d="M17 18l8 3-3 8-8-3z" fill="currentColor"/><path d="M5 3h6" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/><circle cx="6" cy="26" r="2" fill="#8fb3c4"/><circle cx="11" cy="29" r="1.6" fill="#8fb3c4"/></svg>'
_I_RUN = '<svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="19" cy="5" r="3.2" fill="currentColor"/><path d="M18 9l-3 9M17 12l-6 2M17 12l6 4M15 18l-6 5M15 18l5 5 1 6" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M25 4l2-2M27 8h3M26 12l2 2" stroke="#8fb3c4" stroke-width="1.8" stroke-linecap="round"/></svg>'

KIS_LISTS = [
    ("yuru", _I_WALK, "Buzlu ya da karlı yolda yürüyüş", [
        "Kaymayan tabanlı ayakkabı ya da bot giydim.",
        "Ellerim boşta, cebimde değil; tırabzan varsa tutunacağım.",
        "Kısa ve yavaş adımlarla, tabanımın tamamıyla basarak yürüyeceğim.",
        "Dizlerimi hafifçe büküp ağırlığımı ayaklarımın üzerinde tutacağım.",
        "Acele etmeyeceğim; yola erken çıktım ve en güvenli yolu seçtim.",
        "Buzlu kaldırım kenarlarından, eğimlerden ve basamaklardan mümkünse kaçınacağım; araçtan inerken öne adım atmak yerine ayaklarımı aşağıya koyacağım.",
    ]),
    ("kar", _I_SHOVEL, "Kar küreme", [
        "Kalp hastalığım, geçirilmiş kalp krizim ya da inmem veya risk etkenim (sigara, yüksek tansiyon, diyabet, yüksek kolesterol, fazla kilo, hareketsiz yaşam) varsa kar küremeyi başkasına bırakıyorum.",
        "Yavaş başlayıp kendi hızımda çalışacağım.",
        "Karı kaldırıp atmak yerine iteceğim ya da süpüreceğim; küreği az doldurup çok sayıda hafif yük taşıyacağım.",
        "Katmanlı giyindim; şapka ve eldiven taktım, ağzımı ve burnumu örttüm.",
        "Ağır yükün altında nefesimi tutmayacağım.",
        "Göğüs ağrısı ya da baskısı, baş dönmesi, çarpıntı ya da nefes darlığı olursa hemen bırakacağım; birkaç dakikada geçmezse 112'yi arayacağım, geçse bile aynı gün hekime başvuracağım.",
    ]),
    ("egz", _I_RUN, "Soğukta egzersiz", [
        "Hava durumunu ve rüzgârı kontrol ettim; yağmurda ya da çok soğukta içeride egzersiz yapacağım.",
        "Kalın tek kat yerine çıkarılabilir katlar giydim; tenimin üstünde pamuk değil, teri uzaklaştıran ince bir kat var.",
        "Ellerim, kulaklarım ve başım örtülü.",
        "Isınmaya her zamankinden uzun, yaklaşık iki kat zaman ayıracağım; sonunda soğuma yapacağım.",
        "Susamasam da egzersizden önce, sırasında ve sonra su içeceğim.",
        "Karanlıkta yansıtıcı kıyafet giyiyorum.",
    ]),
]

KIS_PICK = "\n".join(
    f'          <button type="button" data-k="{k}" aria-pressed="{"true" if i == 0 else "false"}" aria-controls="kis-{k}">{ic}<span>{t}</span></button>'
    for i, (k, ic, t, _) in enumerate(KIS_LISTS))
KIS_PANELS = "\n".join(
    f'''        <div class="kis-p" id="kis-{k}" data-k="{k}"{"" if i == 0 else " hidden"}>
          <ul class="kis-list">
{chr(10).join(f'            <li><label><input type="checkbox"><span>{it}</span></label></li>' for it in items)}
          </ul>
        </div>''' for i, (k, _, _, items) in enumerate(KIS_LISTS))

KIS_FAQ = [
    ("Soğuk hava kalbi neden zorlar?", "Soğuk hava damarları daraltır; bu da tansiyonu yükseltir ve kalbi besleyen damarları daraltabilir. Kar küremede buna ağırlıklı kol işi, kasların hareket etmeden sabit biçimde kasılması, ağır yük altında farkında olmadan nefes tutma ve ayakta hareketsiz durunca kanın bacaklarda toplanması eklenir. Bu yüzden Amerikan Kalp Derneği kar küremenin kalp krizi ya da ani kalp durması riskini artırabileceği konusunda uyarıyor."),
    ("Penguen gibi yürümek neden işe yarar?", "Kısa adımlar, tabanın tamamıyla basmak, hafif bükülü dizler ve yana açılan kollar ağırlık merkezinizi ayaklarınızın üzerinde tutmanıza yardım eder."),
    ("Kışın dışarıda mı, içeride mi egzersiz yapmalıyım?", "Uygun önlemlerle soğukta da egzersiz yapılabilir. Ancak yağmurda, çok soğukta ya da sert rüzgârda egzersizi kısaltmak ya da içeride yapmak daha güvenlidir. İçeride egzersiz yapmak, egzersizi hiç yapmamaktan iyidir."),
    ("Astımım, kalp hastalığım ya da Raynaud'um var; soğukta egzersiz yapabilir miyim?", "Astım, kalp ya da akciğer hastalığı, Raynaud gibi durumlarınız varsa soğukta egzersiz için alınacak önlemleri ve ilaçlarınızı önceden hekiminizle konuşun. Soğuk hava astımı kötüleştirebilir. Ellerde ve ayaklarda soğuğa aşırı duyarlılık için sürekli üşüme rehberine de bakabilirsiniz."),
    ("Düşersem ne yapmalıyım?", "Acele etmeyin; önce bir yerinizin incinip incinmediğini kontrol edin. Başınızı, boynunuzu ya da sırtınızı incittiyseniz, bacağınıza yük veremiyorsanız ya da kalkamıyorsanız 112'yi arayın. Yürüyebilseniz bile geçmeyen kalça ya da kasık ağrısında beklemeden hekime başvurun. Kan sulandırıcı ilaç kullanıyorsanız ve başınızı çarptıysanız, belirtiniz olmasa bile aynı gün değerlendirilmelisiniz. Güvenle kalkmanın adımlarını “düştükten sonra yerden kalkma” rehberinde anlattım."),
]

KIS_SRC = [
    "NHS Greater Glasgow and Clyde'ın penguen yürüyüşü önerileri. Saqib F. " + ext("https://uk.news.yahoo.com/walk-safely-icy-conditions-copy-095749644.html", "How to walk safely in icy conditions...copy penguins, says NHS") + ". The Independent / Yahoo News UK, 19 January 2024.",
    "Heartland Center for Occupational Health and Safety (Iowa Üniversitesi). " + ext("https://heartland.public-health.uiowa.edu/2017/11/13/1187-2", "This winter, keep safe by walking like a penguin") + ". 13 November 2017.",
    "Ohio State University Environmental Health and Safety. " + ext("https://ehs.osu.edu/safety-brief-penguin-walk", "Safety brief: walk like a penguin this winter") + ".",
    "Johns Hopkins University, Health, Safety and Environment. " + ext("https://hub.jhu.edu/at-work/2018/01/03/how-to-keep-yourself-safe-this-winter/", "How to keep yourself safe this winter") + ". 3 January 2018.",
    "University of Alberta. " + ext("https://www.ualberta.ca/environment-health-safety/news-and-events/news-and-alerts/2021/slippery-surfaces-safety-tips.html", "Slippery surfaces: safety tips") + ". 20 September 2021.",
    "American Heart Association. " + ext("https://newsroom.heart.org/news/snow-shoveling-cold-temperatures-combine-for-perfect-storm-of-heart-health-hazards", "Snow shoveling, cold temperatures combine for perfect storm of heart health hazards") + ". 11 January 2024.",
    "Auger N, Potter BJ, Smargiassi A, Bilodeau-Bertrand M, Paris C, Kosatsky T. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC5305403", "Association between quantity and duration of snowfall and risk of myocardial infarction") + ". CMAJ. 2017;189(6):E235–E242. Basın bülteni: " + ext("https://www.eurekalert.org/news-releases/680328", "EurekAlert") + ".",
    "Alter DA. " + ext("https://www.cmaj.ca/content/cmaj/189/6/E225.full.pdf", "The eco–biological–behavioural perfect storm that follows heavy snowfall") + ". CMAJ. 2017;189(6):E225–E226.",
    "Harvard Health Publishing. " + ext("https://www.health.harvard.edu/blog/protect-your-heart-when-shoveling-snow-201101151153", "Protect your heart when shoveling snow") + ". 15 January 2011; güncelleme: 28 February 2020.",
    "American Heart Association. " + ext("https://www.heart.org/en/health-topics/heart-attack/warning-signs-of-a-heart-attack", "Warning signs of a heart attack") + ".",
    "Resuscitation Council UK. " + ext("https://www.resus.org.uk/professional-library/2025-resuscitation-guidelines/adult-basic-life-support-guidelines", "Adult basic life support guidelines") + ". 2025.",
    "Mayo Clinic News Network. " + ext("https://newsnetwork.mayoclinic.org/discussion/mayo-clinic-q-and-a-exercise-safety-in-cold-weather/", "Mayo Clinic Q and A: exercise safety in cold weather") + ". 2 March 2023.",
    "Mayo Clinic News Network. " + ext("https://newsnetwork.mayoclinic.org/discussion/tuesday-tips-exercising-outdoors-in-winter/", "Tuesday tips: exercising outdoors in winter") + ". 17 December 2019.",
    "Mayo Clinic News Network. " + ext("https://newsnetwork.mayoclinic.org/discussion/outside-exercise-in-cold-conditions/", "Outside exercise in cold conditions") + ". 7 February 2019.",
    "Mayo Clinic. " + ext("https://www.mayoclinic.org/diseases-conditions/hypothermia/symptoms-causes/syc-20352682", "Hypothermia: symptoms and causes") + ".",
    "Mayo Clinic. " + ext("https://www.mayoclinic.org/first-aid/first-aid-frostbite/basics/art-20056653", "Frostbite: first aid") + ".",
    "NHS. " + ext("https://www.nhs.uk/conditions/head-injury-and-concussion/", "Head injury and concussion") + ".",
]

KIS_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Kendine iyi bak</p>
    <h1>Kışın güvenle hareket</h1>
    <p class="lede">Kış, hareketi bırakma mevsimi değil; ama buzlu kaldırım, kar küreme ve soğuk hava kendi önlemlerini ister. Bu rehber buzda penguen gibi yürümeyi, kar kürerken kalbinizi korumayı ve soğukta güvenle egzersiz yapmayı anlatıyor. Bugün ne yapacağınızı seçin; size uygun hazırlık listesini birlikte işaretleyelim.</p>
    <p class="meta">Son güncelleme: 6 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>Penguen gibi</b><span>Buzda kısa adım, tabanın tamamıyla basmak, kollar yanda</span></div>
        <div class="stat"><b>%75+</b><span>Ağır yüklerle kar küremek, en yüksek kalp hızınızın %75'inden fazlasını gerektirebilir</span></div>
        <div class="stat"><b>Ertesi gün</b><span>Kanada'nın Quebec eyaletinde yoğun kar yağışını izleyen gün erkeklerde kalp krizi daha sık görüldü</span></div>
        <div class="stat"><b>Katman katman</b><span>Kalın tek kat yerine, ısındıkça çıkarılabilen katlar</span></div>
      </div>
    </div>
  </section>

  <section id="hazirlik">
    <div class="wrap">
      <p class="eyebrow">Hazırlık listesi</p>
      <h2>Bugün ne yapacaksınız?</h2>
      <div class="kis" id="kis">
        <div class="kis-pick" role="group" aria-label="Bugün ne yapacaksınız?">
{KIS_PICK}
        </div>
{KIS_PANELS}
        <div class="kis-bar" aria-hidden="true"><i></i></div>
        <p class="kis-ok" hidden>Hazırsınız. Yine de kendinizi kötü hissederseniz durun; acele etmeyin.</p>
      </div>
    </div>
  </section>

  <section id="penguen">
    <div class="wrap two">
      <div>
        <h2>Buzda penguen gibi yürüyün</h2>
        <p class="soft">İskoçya'daki bir NHS kurumu ve ABD'de iş güvenliği uzmanları buzlu havada penguen gibi yürümeyi öneriyor. Amaç, ağırlık merkezinizi ayaklarınızın üzerinde tutmak:</p>
        <ul class="dots">
          <li>Dizlerinizi hafifçe bükün, bacaklarınız gevşek olsun.</li>
          <li>Ayak uçlarınızı hafifçe dışa çevirin.</li>
          <li>Kollarınızı yanlara açın; ellerinizi cebinizde tutmayın.</li>
          <li>Kısa ve yavaş adımlar atın, tabanınızın tamamıyla basın.</li>
          <li>Ağırlık merkezinizi ayaklarınızın üzerinde tutun.</li>
        </ul>
        <p class="soft">Araçtan inerken ya da kaldırımdan inerken öne doğru adım atmak yerine ayaklarınızı doğrudan aşağıya koyun. Kaygan olabilecek bir yere basmadan önce ayağınızla hafifçe yoklayın.</p>
      </div>
      <div>
        <div class="kis-figs">
          {KIS_FIG_NO}
          {KIS_FIG_OK}
        </div>
      </div>
    </div>
  </section>

  <section id="kar">
    <div class="wrap">
      <p class="eyebrow">Kar küreme ve kalp</p>
      <h2>Kar küremek sanıldığından ağır bir iş</h2>
      <div class="two">
        <div>
          <p class="soft">Amerikan Kalp Derneği'ne göre kar küremek, özellikle düzenli egzersiz yapmayanlarda kalbe ek yük bindirebilir ve kalp krizi ya da ani kalp durması riskini artırabilir. Nedenleri:</p>
          <ul class="dots">
            <li>İş çoğunlukla kollarla yapılır; kol işi kalbi bacak işinden daha çok zorlar.</li>
            <li>Kaslar çoğu zaman hareket etmeden, sabit biçimde kasılır (statik çalışma).</li>
            <li>Ağır yükün altında insan farkında olmadan nefesini tutar; bu da nabzı ve tansiyonu yükseltir.</li>
            <li>Ayakta hareketsiz durunca kan bacaklarda toplanır.</li>
            <li>Soğuk hava damarları daraltır, tansiyonu yükseltir ve kalbi besleyen damarları daraltabilir.</li>
          </ul>
          <p class="soft">Dernek, bypass ya da anjiyoplasti (kalp damarına balon veya stent) geçirmiş kişilerin hiçbir koşulda kar kürememesi gerektiğini belirtiyor.</p>
        </div>
        <div>
          <p class="soft">Kanada'nın Quebec eyaletinde 1981–2014 yılları arasında (yatışlar 1989–2014, ölümler 1981–2013), kasım–nisan aylarındaki 128.073 kalp krizi nedeniyle hastaneye yatışın ve 68.155 kalp krizi ölümünün incelendiği bir çalışmada, kar yağışını izleyen gün kalp krizi olasılığı erkeklerde arttı, kadınlarda artmadı. Hem yağan karın miktarı hem de yağışın süresi riskle ilişkiliydi; bu ilişki esas olarak erkeklerde görüldü. Araştırmacılar bu ilişkinin başlıca nedeninin kar küreme olabileceğini düşünüyor, ama çalışmada kar küreme alışkanlıklarına dair bilgi yoktu. Ağır yüklerle kar küremek en yüksek kalp hızının %75'inden fazlasını gerektirebiliyor. Bir gözlem çalışması olduğu için neden-sonuç ilişkisini kanıtlamaz.</p>
          <p class="soft">Çalışmaya eşlik eden yorumda, en yüksek riskin kalp-damar hastalığı ya da risk etkeni olan, kondisyonu düşük ya da hareketsiz yaşayan 50 yaş üstü erkeklerde olabileceği belirtiliyor. Çalışmanın kendisinde ise risk artışı yaştan, kalp-damar hastalığından ve risk etkenlerinden bağımsız olarak görüldü.</p>
        </div>
      </div>
      <div class="callout"><p><strong>Kar kürerken göğüs ağrısı ya da baskısı, baş dönmesi ya da çarpıntı olursa hemen bırakıp oturun.</strong> Belirtiler birkaç dakika içinde geçmezse ya da ağrı şiddetliyse, kola, omza, çeneye, boyna ya da sırta yayılıyorsa, nefes darlığı, soğuk terleme ya da bulantı eşlik ediyorsa beklemeden 112'yi arayın. Belirtiler geçse bile aynı gün bir hekime başvurun; hekime görünmeden yeniden kar küremeyin.</p><p><strong>Biri yere yığılırsa:</strong> seslenince ve omzuna dokununca yanıt vermiyor ve normal nefes almıyorsa (hiç nefes almıyor ya da yalnızca hırıltılı, iç çeker gibi soluk alıyorsa) hemen 112'yi arayın, telefonu hoparlöre alın ve göğsün ortasına sert ve hızlı basmaya başlayın; 112 görevlisi size yol gösterebilir. Yakında otomatik eksternal defibrilatör (OED) varsa birinin getirmesini isteyin. Emin değilseniz göğüs basısına başlayın.</p></div>
    </div>
  </section>

  <section id="egzersiz">
    <div class="wrap two">
      <div>
        <h2>Soğukta egzersiz</h2>
        <ul class="dots">
          <li><b>Havaya bakın:</b> Yağmurda ıslanmak soğuğa karşı savunmasız bırakır; çok soğukta ya da sert rüzgârda egzersizi kısaltın ya da içeride yapın.</li>
          <li><b>Katmanlı giyinin:</b> Tenin üstüne teri uzaklaştıran ince bir kat, üstüne yün ya da polar, en dışa su geçirmeyen ve nefes alan bir kat. Fazla kalın giyinmek sık yapılan bir hatadır; terledikçe bir kat çıkarın.</li>
          <li><b>Uçları koruyun:</b> Soğukta kan gövdede toplanır; ellerinizi, ayaklarınızı ve başınızı eldiven, bere ve kalın çorapla koruyun.</li>
          <li><b>Isınmayı uzatın:</b> Isınmaya her zamankinden yaklaşık iki kat zaman ayırın ve sonunda soğuma yapın.</li>
          <li><b>Su için:</b> Soğukta susuzluk daha zor fark edilir; susamasanız da egzersizden önce, sırasında ve sonra için.</li>
          <li><b>Görünür olun:</b> Karanlıkta yansıtıcı kıyafet giyin; buz ve karda kaymayan tabanlı ayakkabı seçin.</li>
        </ul>
      </div>
      <div>
        <h2>Soğuğun uyarı işaretleri</h2>
        <p class="soft"><b>Donma:</b> Erken belirtileri uyuşma, his kaybı ya da batma hissidir; en sık yanaklar, burun, kulaklar, eller ve ayaklar etkilenir. Soğuktan çıkın; bölgeyi ovalamadan, ılık suda (yaklaşık yarım saat) yavaşça ısıtın. Soba, ısıtıcı, saç kurutma makinesi ya da ısıtma yastığı gibi doğrudan ısı kullanmayın; uyuşmuş deri kolayca yanar. Yeniden donma olasılığı varsa bölgeyi çözdürmeyin; mümkünse donmuş ayakla yürümeyin. Uyuşma geçmiyorsa ya da derinin rengi değişip sert veya mumsu görünüyorsa beklemeden acil servise başvurun.</p>
        <p class="soft"><b>Vücut ısısının düşmesi (hipotermi):</b> Şiddetli titreme, konuşmanın bozulması (dilin dolanması), sakarlık ve koordinasyon kaybı, aşırı yorgunluk, uyku hali ya da kafa karışıklığı. Kişi çoğu zaman durumunun farkında olmaz; bu belirtileri yanınızdaki birinde görürseniz hemen 112'yi arayın. Yardım gelene kadar kişiyi sarsmadan sıcak bir yere alın, ıslak giysilerini dikkatle çıkarıp kuru giysi ya da battaniyeyle sarın. Yaşlılarda ve küçük çocuklarda risk daha yüksektir.</p>
        <p class="soft">İçeride hareket etmek, hiç hareket etmemekten iyidir: <a href="guc-devresi.html">evde güç devresi</a>, <a href="hareket-atistirmaliklari.html">hareket atıştırmalıkları</a> ve <a href="denge-antrenmani.html">denge antrenmanı</a> kışın evde yapabileceğiniz seçenekler.</p>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(KIS_FAQ)}
      <p class="soft" style="margin-top:18px">Düşmeleri önlemek için <a href="dusme-onleme.html">düşmeleri önleme ve denge</a>, düştükten sonra güvenle kalkmak için <a href="dustukten-sonra-kalkma.html">düştükten sonra yerden kalkma</a>, ellerde ve ayaklarda soğuğa aşırı duyarlılık için <a href="surekli-usume.html">sürekli üşüme</a> rehberine bakabilirsiniz.</p>
    </div>
  </section>

  <section id="uyari">
    <div class="wrap">
      <h2>Ne zaman hemen yardım çağırmalı?</h2>
      <p class="soft"><strong>Hemen 112'yi arayın:</strong></p>
      <ul class="dots redflags">
        <li>Kar kürerken ya da soğukta egzersiz yaparken başlayan göğüs ağrısı ya da baskısı, nefes darlığı, baş dönmesi ya da çarpıntı, durup dinlendikten birkaç dakika sonra geçmiyorsa; ağrı kola, çeneye, boyna ya da sırta yayılıyorsa ya da soğuk terleme veya bulantı eşlik ediyorsa</li>
        <li>Yanıt vermeyen ve normal nefes almayan biri (telefonu hoparlöre alıp göğüs basısına başlayın)</li>
        <li>Yanınızdaki birinde şiddetli titreme, konuşmanın bozulması (dilin dolanması), sakarlık, uyku hali ya da kafa karışıklığı (vücut ısısı düşmüş olabilir; kişi çoğu zaman durumunun farkında olmaz)</li>
        <li>Düştükten sonra bacağınıza yük veremiyorsanız ya da bacağınızda kısalma veya dışa dönme varsa (hareket etmeden bekleyin)</li>
        <li>Düşüp başınızı, boynunuzu ya da sırtınızı incittiyseniz ya da kalkamıyorsanız</li>
        <li>Başını çarpan birinde bilinç kaybı, uyanık kalamama, nöbet, konuşmada, anlamada, yürümede ya da dengede güçlük veya davranış değişikliği</li>
      </ul>
      <p class="soft"><strong>Beklemeden başvurun:</strong></p>
      <ul class="dots redflags">
        <li>Eforla başlayıp dinlenince geçen göğüs ağrısı, baskı ya da nefes darlığı (aynı gün)</li>
        <li>Yürüyebiliyor olsanız bile düşmeden sonra geçmeyen kalça ya da kasık ağrısı</li>
        <li>Başınızı çarptıktan sonra kusma ya da baş dönmesi; kan sulandırıcı ilaç kullanıyorsanız belirtiniz olmasa bile (aynı gün)</li>
        <li>Isınmaya rağmen geçmeyen uyuşma ya da rengi değişip sertleşen, mumsu görünen deri (donma olabilir; acil servise başvurun)</li>
      </ul>
      {CTA_CARD("Kışın hareket, denge ve düşme riskiniz", "kışın güvenle hareket ve düşme önleme")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(KIS_SRC)}
    </div>
  </section>
</main>'''

KIS_JS = """<script>
(function(){
  var box = document.getElementById('kis'); if (!box) return;
  var btns = [].slice.call(box.querySelectorAll('.kis-pick button')), bar = box.querySelector('.kis-bar i'), ok = box.querySelector('.kis-ok');
  function cur(){ return box.querySelector('.kis-p:not([hidden])'); }
  function upd(){
    var p = cur(); if (!p) return;
    var all = p.querySelectorAll('input'), n = 0;
    for (var i = 0; i < all.length; i++) if (all[i].checked) n++;
    bar.style.width = (all.length ? Math.round(100 * n / all.length) : 0) + '%';
    ok.hidden = !(all.length && n === all.length);
  }
  btns.forEach(function(b){
    b.addEventListener('click', function(){
      var k = b.getAttribute('data-k');
      btns.forEach(function(x){ x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      [].forEach.call(box.querySelectorAll('.kis-p'), function(p){ p.hidden = p.getAttribute('data-k') !== k; });
      upd();
    });
  });
  box.addEventListener('change', upd);
  upd();
})();
</script>
"""

page("kisin-hareket.html", "Kışın Güvenle Hareket",
     "Buzda penguen gibi yürümek, kar kürerken kalbi korumak ve soğukta güvenle egzersiz: etkileşimli hazırlık listesi, uyarı işaretleri ve kaynaklar.",
     "kisin-hareket.html", NECK_CSS + KIS_CSS, KIS_BODY, KIS_JS,
     seo_title="Kışın Güvenle Hareket: Buzda Yürüme, Kar Küreme ve Soğukta Egzersiz | İhsan Eren",
     condition="Kışın düşme ve soğuk hava", faq_items=KIS_FAQ)
