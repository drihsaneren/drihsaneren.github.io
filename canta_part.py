# -*- coding: utf-8 -*-
# GÖRÜNMEZ ÇANTA: boyun, bel ve stres (Kendine iyi bak, yıldızlı; 1 Aralık 2026).
# Kullanıcı isteği: "kendine iyi bak kısmına yıldızlılarla aynı kalitede eklemeler; boyun ağrısı ve stres, bel ağrısı ve stres,
# ayrı ayrı ve birlikte; hastalık rehberiyle bağlantılı". kapi_part.py'den SONRA exec edilir (KAPI_CSS, WAKE_JS, SV, faq, src_list, ext).
# Yapı: çanta haritası (nerede taşıyorsunuz?) -> sesli 6 dk seans (nefes, çene, omuz, boyun/bel hareketleri, zihin kartı)
# -> 14 taş + 14 bilim kartı -> gün içi çanta kontrolü -> kanıt pusulası -> SSS -> uyarı işaretleri -> kaynaklar.
# Arayüz metinlerinin hepsi HTML'de (.gc-s [data-k], .gc-mv); betikte görünen metin yok (EN hattı için).

GC_CSS = KAPI_CSS + """
  :root{--g-n:#8fa476;--g-b:#d8b25e;--g-s:#8fb3c4}
  .gc-art{width:min(300px,74vw);margin:0 auto;display:block}
  .gc-art svg{width:100%;height:auto;overflow:visible}
  .gc-bag .bag{fill:rgba(216,178,94,.05);stroke:#d8b25e;stroke-width:3;stroke-dasharray:7 6}
  .gc-bag .strap{fill:none;stroke:#d8b25e;stroke-width:3;stroke-dasharray:5 5;stroke-linecap:round}
  .gc-bag .pp{fill:none;stroke:#8fa476;stroke-width:11;stroke-linecap:round;stroke-linejoin:round}
  .gc-bag .hd{fill:#8fa476}
  .gc-bag .gr{stroke:rgba(236,229,207,.25);stroke-width:3;stroke-linecap:round}
  .gc-bag .st{fill:rgba(236,229,207,.58);transition:opacity .9s ease,transform .9s cubic-bezier(.2,.8,.2,1);transform-box:fill-box;transform-origin:center}
  .gc-bag .st.gone{opacity:0;transform:translateY(-60px) scale(.6)}
  .gc-art.float .st{animation:gcfl 5s ease-in-out infinite}
  .gc-art.float .st:nth-of-type(3n){animation-delay:-1.6s}.gc-art.float .st:nth-of-type(3n+1){animation-delay:-3.2s}
  @keyframes gcfl{0%,100%{transform:translateY(0)}50%{transform:translateY(-2.5px)}}
  @media (prefers-reduced-motion:reduce){.gc-art.float .st{animation:none}.gc-bag .st{transition:none}}

  /* harita */
  .gc-map{display:grid;grid-template-columns:200px minmax(0,1fr);gap:clamp(16px,3vw,34px);align-items:start}
  @media (max-width:640px){.gc-map{grid-template-columns:120px minmax(0,1fr)}}
  .gc-body svg{width:100%;height:auto;overflow:visible}
  .gc-body .sil{fill:none;stroke:rgba(236,229,207,.32);stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
  .gc-body .z{fill:rgba(236,229,207,.06);stroke:rgba(236,229,207,.22);stroke-width:1.2;cursor:pointer;transition:fill .35s ease,stroke .35s ease}
  .gc-body .z:hover{fill:rgba(216,178,94,.18)}
  .gc-body .z.on{fill:rgba(216,178,94,.55);stroke:var(--g-b);filter:drop-shadow(0 0 7px rgba(216,178,94,.65))}
  .gc-chips{display:flex;flex-wrap:wrap;gap:7px;margin:4px 0 14px}
  .gc-chips button{all:unset;box-sizing:border-box;cursor:pointer;min-height:38px;padding:7px 14px;border-radius:999px;border:1px solid var(--line-strong);font-size:14.5px;color:var(--ink-soft);line-height:1.3}
  .gc-chips button:hover{border-color:var(--g-b);color:var(--ink)}
  .gc-chips button[aria-pressed="true"]{background:var(--g-b);border-color:var(--g-b);color:var(--ground);font-weight:600}
  .gc-chips button:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
  .gc-why{display:grid;gap:10px;margin:0}
  .gc-why article{border:1px solid var(--line);border-left:3px solid var(--g-b);border-radius:12px;padding:12px 14px;background:var(--ground-2);display:grid;gap:4px}
  .gc-why article[hidden]{display:none}
  .gc-why h3{font-size:19px}
  .gc-why p{margin:0;font-size:15px;color:var(--ink-soft)}
  .gc-why a{font-size:14px;font-weight:600;color:var(--foil)}
  .gc-path{margin:14px 0 0;padding:14px 16px;border-radius:12px;background:var(--ground);border:1px solid var(--line);color:var(--ink-soft);font-size:15.5px}
  .gc-path b{color:var(--ink)}
  .gc-path .cta{margin-top:10px}

  /* seans */
  .gc-tool .k-steps{grid-template-columns:repeat(7,minmax(0,1fr))}
  @media (max-width:560px){.gc-tool .k-steps li{font-size:9.5px;letter-spacing:0}}
  .gc-tool .k-sl .r input{accent-color:var(--g-b)}
  .gc-lbl{font-weight:600;color:var(--ink);margin:16px 0 2px;font-size:15px}
  .gc-orb{width:min(190px,48vw);aspect-ratio:1;border-radius:50%;background:radial-gradient(circle at 50% 42%,rgba(143,179,196,.62),rgba(143,179,196,.10) 70%);border:1.5px solid rgba(143,179,196,.85);transform:scale(.6);box-shadow:0 0 40px rgba(143,179,196,.25)}
  .gc-stage{min-height:250px}
  .gc-stage .an{background:var(--paper);border-radius:14px;padding:12px 10px}
  .gc-stage .an svg{max-width:230px}
  @media (max-width:760px){.gc-stage .an svg{max-width:170px}}
  .gc-ph{font-family:var(--display);font-size:clamp(19px,2.6vw,23px);color:var(--foil);margin:0 0 4px;min-height:1.4em}
  .gc-note{font-size:14px;color:var(--muted);margin:6px 0 0}
  .gc-card{margin:8px 0 0;padding:clamp(18px,3vw,26px);border-radius:16px;background:radial-gradient(120% 140% at 0% 0%,rgba(216,178,94,.14),transparent 60%),var(--ground);border:1px solid var(--line-strong)}
  .gc-card blockquote{margin:0;font-family:var(--display);font-size:clamp(21px,3vw,27px);line-height:1.35;color:var(--ink)}
  .gc-res .row{grid-template-columns:110px minmax(0,1fr) 92px}
  @media (max-width:480px){.gc-res .row{grid-template-columns:84px minmax(0,1fr) 76px;gap:10px}.gc-res .row > span{font-size:13.5px}}
  .gc-res .r1 .bars i.post{background:var(--g-n)}.gc-res .r2 .bars i.post{background:var(--g-b)}.gc-res .r3 .bars i.post{background:var(--g-s)}
  .gc-unlock{margin:14px 0 0;padding:12px 14px;border-radius:12px;border:1px dashed var(--g-b);color:var(--ink-soft);font-size:15px}
  .gc-unlock b{color:var(--ink)}
  .gc-acts{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}

  /* taşlar */
  .gc-stones{display:grid;grid-template-columns:minmax(0,260px) minmax(0,1fr);gap:clamp(18px,4vw,44px);align-items:center;margin:8px 0 18px}
  @media (max-width:720px){.gc-stones{grid-template-columns:1fr}}
  .gc-count{font-family:var(--display);font-size:clamp(28px,4vw,38px);color:var(--ink);margin:0}
  .gc-count small{font-family:var(--body);font-size:15px;color:var(--muted);margin-left:8px}
  .gc-cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;counter-reset:gc}
  @media (max-width:760px){.gc-cards{grid-template-columns:1fr}}
  .gc-cards article{counter-increment:gc;border:1px solid var(--line);border-radius:14px;padding:16px 16px 14px;background:var(--ground-2);display:grid;gap:7px;align-content:start;position:relative;scroll-margin-top:96px}
  .gc-cards article::before{content:counter(gc);position:absolute;right:14px;top:10px;font-family:var(--display);font-size:24px;color:rgba(236,229,207,.22)}
  .gc-cards h3{font-size:19px;padding-right:26px}
  .gc-cards p{margin:0;font-size:15px;color:var(--ink-soft)}
  .gc-cards .src{font-size:13px;color:var(--muted)}
  .gc-cards .lock{display:none;font-size:14px;color:var(--muted)}
  .gc-cards.js article.lk{border-style:dashed;background:transparent}
  .gc-cards.js article.lk > :not(h3):not(.lock):not(.bdg){display:none}
  .gc-cards.js article.lk .lock{display:block}
  .gc-cards.all article.lk > :not(.lock){display:revert}
  .gc-cards.all article.lk .lock{display:none}
  .gc-cards article.new{box-shadow:0 0 0 2px var(--g-b)}

  /* kontrol */
  .gc-chk{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:clamp(16px,3vw,32px)}
  @media (max-width:760px){.gc-chk{grid-template-columns:1fr}}
  .gc-tog{display:grid;gap:8px;margin:6px 0 12px}
  .gc-tog button{all:unset;box-sizing:border-box;cursor:pointer;display:flex;align-items:center;gap:12px;min-height:46px;padding:10px 14px;border-radius:12px;border:1px solid var(--line-strong);color:var(--ink-soft);font-size:15.5px}
  .gc-tog button::before{content:"";width:20px;height:20px;border-radius:6px;border:2px solid var(--line-strong);flex:none;transition:background .2s,border-color .2s}
  .gc-tog button[aria-pressed="true"]{color:var(--ink);border-color:var(--g-n)}
  .gc-tog button[aria-pressed="true"]::before{background:var(--g-n);border-color:var(--g-n);box-shadow:inset 0 0 0 3px var(--ground-2)}
  .gc-tog button:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
  .gc-today{font-family:var(--display);font-size:30px;color:var(--ink);margin:0}
  .gc-today small{font-family:var(--body);font-size:14px;color:var(--muted);margin-left:6px}
  .gc-week{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px;align-items:end;height:84px;margin:12px 0 4px}
  .gc-week i{display:block;border-radius:6px 6px 2px 2px;background:rgba(143,164,118,.55);min-height:4px}
  .gc-week i.t{background:var(--g-n)}
  .gc-wl{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px;font-size:12px;color:var(--muted);text-align:center}
  .gc-ban{position:fixed;left:50%;bottom:22px;transform:translateX(-50%);z-index:60;max-width:min(520px,92vw);padding:14px 18px;border-radius:14px;background:var(--ground);border:1px solid var(--g-b);box-shadow:0 12px 40px rgba(0,0,0,.45);color:var(--ink);display:flex;gap:14px;align-items:center}
  .gc-ban[hidden]{display:none}
  .gc-ban button{flex:none}

  /* pusula */
  .gc-comp{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px;margin-top:16px}
  @media (max-width:1040px){.gc-comp{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:560px){.gc-comp{grid-template-columns:1fr}}
  .gc-comp article{border:1px solid var(--line);border-top:3px solid var(--bc);border-radius:14px;padding:14px 14px 12px;background:var(--ground-2);display:grid;gap:8px;align-content:start}
  .gc-comp ul{margin:0;padding:0 0 0 16px;display:grid;gap:7px}
  .gc-comp li{font-size:14.5px;color:var(--ink-soft)}
  .gc-comp p{margin:0;font-size:13.5px;color:var(--muted)}
"""

# ---------------------------------------------------------------- çizimler (SVG içinde yazı yok)
_GC_STONES = [(130, 102, -8), (148, 100, 6), (166, 103, -4), (125, 120, 10), (141, 119, -6), (157, 121, 4), (172, 120, -10),
              (130, 138, 6), (148, 137, -4), (166, 139, 8), (125, 156, -6), (141, 155, 4), (157, 157, -8), (172, 156, 6)]
def _gc_bag_svg(cls=""):
    st = "".join(f'<ellipse class="st" data-i="{i + 1}" cx="{x}" cy="{y}" rx="{8 if r % 4 else 7.4}" ry="{6.2 if r > 0 else 5.6}"/>'
                 for i, (x, y, r) in enumerate(_GC_STONES))
    return (f'<div class="gc-art gc-bag {cls}"><svg viewBox="40 20 190 250" aria-hidden="true">'
            '<path class="gr" d="M50 262 H220"/>'
            '<path class="pp" d="M104 80 C99 104 97 132 101 162"/>'
            '<path class="pp" d="M101 162 L91 210 L95 258 M101 162 L115 208 L123 258"/>'
            '<path class="pp" d="M102 96 L90 130 L97 162"/>'
            '<circle class="hd" cx="103" cy="58" r="18"/>'
            '<rect class="bag" x="113" y="82" width="70" height="92" rx="18"/>'
            '<path class="strap" d="M110 88 C128 86 130 104 108 112 M106 150 C120 152 122 164 110 168"/>'
            f'{st}</svg></div>')
GC_HERO_ART = _gc_bag_svg("float")
GC_BIG_BAG = _gc_bag_svg("big").replace('class="gc-art gc-bag big"', 'class="gc-art gc-bag big" id="gc-bigbag"')

# Ön görünüş beden haritası: bölge kimlikleri seçim çipleriyle aynı
GC_ZONES = [
    ("bas", "Baş"), ("cene", "Çene"), ("boyun", "Boyun ve ense"), ("omuz", "Omuzlar"),
    ("nefes", "Nefes"), ("bel", "Bel"), ("uyku", "Uyku"), ("zihin", "Zihin"),
]
GC_BODY_SVG = '''<svg viewBox="0 0 160 300" aria-hidden="true">
  <path class="sil" d="M80 12 C92 12 100 22 100 34 C100 48 92 58 80 58 C68 58 60 48 60 34 C60 22 68 12 80 12 Z"/>
  <path class="sil" d="M72 58 V72 M88 58 V72 M44 84 Q80 70 116 84 L108 168 H52 Z M44 84 L30 150 L36 186 M116 84 L130 150 L124 186 M58 168 L52 236 L56 292 M102 168 L108 236 L104 292"/>
  <circle class="z" data-z="bas" cx="80" cy="30" r="19"/>
  <path class="z" data-z="cene" d="M67 46 Q80 60 93 46 L91 54 Q80 64 69 54 Z"/>
  <rect class="z" data-z="boyun" x="70" y="59" width="20" height="14" rx="5"/>
  <path class="z" data-z="omuz" d="M42 84 Q80 66 118 84 L116 98 Q80 84 44 98 Z"/>
  <ellipse class="z" data-z="nefes" cx="80" cy="116" rx="25" ry="16"/>
  <rect class="z" data-z="bel" x="54" y="146" width="52" height="20" rx="9"/>
  <path class="z" data-z="uyku" d="M138 14 A13 13 0 1 0 150 32 A10 10 0 1 1 138 14 Z"/>
  <path class="z" data-z="zihin" d="M14 34 C8 34 6 26 12 23 C12 15 22 13 25 19 C29 13 38 16 37 23 C43 24 42 34 36 34 Z"/>
</svg>'''
GC_CHIPS = "".join(f'<button type="button" data-z="{z}" aria-pressed="false">{t}</button>' for z, t in GC_ZONES)

# Bölge açıklamaları (her biri kaynaklı; bağlantılar hastalık rehberlerine)
GC_WHY = [
    ("bas", "Baş", "Gerilim tipi baş ağrısının sık nedenleri arasında stres ve uyku sorunları sayılıyor. Ağrı çoğu zaman başı saran bir bant ya da baskı gibi hissedilir; boyun ve omuz kasları da ağrıyabilir.", "bas-agrisi.html", "Baş ağrısı rehberi"),
    ("cene", "Çene", "Stres, diş sıkma ve gıcırdatmayla ilişkili görünüyor; ancak bu konudaki kanıtın kesinliği düşük. Dinlenirken dişler birbirine değmemeli: dudaklar kapalı, dişler hafifçe ayrık, dil damakta.", "dis-sikma.html", "Diş sıkma rehberi"),
    ("boyun", "Boyun ve ense", "İlk kez boyun ağrısı yaşayanlara bakan çalışmalarda en güçlü risk etkenleri psikososyaldi: çökkün ruh hâli, yüksek rol çatışması ve kişinin kaslarını gergin hissetmesi.", "boyun-agrisi.html", "Boyun ağrısı rehberi"),
    ("omuz", "Omuzlar", "Laboratuvar çalışmalarında zihinsel stres görevleri sırasında omuzdan enseye uzanan trapez kası daha çok kasıldı; kasın kısa gevşeme araları da azaldı.", "kas-gevsetme.html", "Kas gevşetme: sesli rehber"),
    ("nefes", "Nefes", "Stresli anlarda birçok kişi nefesinin hızlandığını ya da sıkıştığını fark eder. Burundan iki kez alıp ağızdan uzun vermeye dayanan 5 dakikalık bir nefes egzersizi, bir çalışmada bir ayda olumlu duyguları meditasyondan daha çok artırdı.", "ic-cekis.html", "5 dakikalık iç çekiş nefesi"),
    ("bel", "Bel", "Bel ağrısının uzun sürmesinde araştırmalarda en tutarlı öne çıkan etkenler ruhsal sıkıntı ve çökkün ruh hâli oldu. Bu, ağrının hayali olduğu anlamına gelmez; ruhsal yükün ağrıyı besleyebilecek etkenlerden biri olabileceğini düşündürür.", "bel-agrisi.html", "Bel ağrısı rehberi"),
    ("uyku", "Uyku", "Uyku ve ağrı birbirini etkiler. Araştırmalar, uyku sorunlarının sonraki ağrıyı, ağrının sonraki uykuyu öngördüğünden daha güçlü öngördüğünü gösteriyor.", "uyku.html", "İyi uyku için"),
    ("zihin", "Zihin", "Ağrı vücudun alarm sistemidir. Kaygı, yorgunluk ve “kötü bir şey oluyor” düşüncesi bu alarmın sesini açabilir; alarmın sesinin yüksekliği her zaman hasarın büyüklüğünü göstermez.", "agriyi-anlamak.html", "Ağrıyı anlamak"),
]
def _gc_why():
    return "\n".join(f'<article data-z="{z}" hidden><h3>{t}</h3><p>{p}</p><a href="{h}">{l} →</a></article>' for z, t, p, h, l in GC_WHY)

# Seans hareketleri (tanımlar HTML'de; betik yalnızca kimlik ve süre kullanır)
def _gc_mv(mid, title, cue, figure, extra=""):
    return f'<div class="gc-mv" data-id="{mid}"{extra}><h4>{title}</h4><p class="c">{cue}</p><div class="f">{figure}</div></div>'
GC_MOVES = "\n".join([
    _gc_mv("nefes", "İki kez alın, uzun verin", "Burundan nefes alın, sonuna kısa bir nefes daha ekleyin; sonra ağızdan yavaşça, acele etmeden verin. Omuzlarınızı kaldırmayın. Başınız dönerse normal nefesinize dönün.", '<div class="gc-orb" id="gc-orb"></div>'),
    _gc_mv("cene", "Çeneyi bırakın", "Dudaklarınız kapalı, dişleriniz birbirinden hafifçe ayrık olsun; dilinizin ucu üst ön dişlerinizin hemen arkasında, damakta dursun. Alnınızı ve gözlerinizin çevresini de gevşetin.", SV["jaw_rest"]),
    _gc_mv("omuz", "Omuzları sıkın ve bırakın", "Omuzlarınızı kulaklarınıza doğru kaldırın ve ağrıtmadan, orta güçte 5 saniye sıkın. Sonra birden bırakın ve 10 saniye boyunca farkı hissedin.", SV["ly_shrug"]),
    _gc_mv("chin", "Çene içe çekme", "Dik oturun ya da durun, gözleriniz karşıya baksın. Başınızı eğmeden çenenizi düz bir çizgide geriye çekin, çift çene yapar gibi. Ensenizin uzadığını hissedin, birkaç saniye tutup bırakın.", SV["chin"]),
    _gc_mv("rot", "Boyun döndürme", "Omuzlarınızı sabit tutun. Başınızı yavaşça sağa çevirin, rahat olan son noktada 2–3 saniye bekleyin, sonra aynı şekilde sola çevirin.", SV["rot"]),
    _gc_mv("side", "Yana germe", "Oturuyorsanız sağ elinizle sandalyenin kenarını tutun; ayaktaysanız sağ kolunuzu yanınızda serbest bırakın. Sol kulağınızı sol omzunuza doğru yaklaştırın; boynunuzun sağ yanında hafif bir gerginlik hissedin. Omzunuzu kaldırmayın.", SV["side"]),
    _gc_mv("scap", "Kürek kemiği sıkıştırma", "Omuzlarınızı kulaklarınıza kaldırmadan, kürek kemiklerinizi geriye ve biraz aşağıya doğru birbirine yaklaştırın. 5 saniye tutup bırakın.", SV["scap"]),
    _gc_mv("walk", "Yerinde yürüyüş", "Yerinde, kollarınızı serbestçe sallayarak rahat bir tempoda yürüyün. Belinizi ve kalçanızı hareketin içinde gevşek bırakın.", SV["walk"].replace("<figcaption>Tempolu yürüyüş</figcaption>", "<figcaption>Yerinde yürüyüş</figcaption>")),
    _gc_mv("walks", "Oturarak yerinde yürüyüş", "Sandalyede dik oturun. Dizlerinizi sırayla, yürür gibi kaldırıp indirin; kollarınızı da sallayın.", SV["dm_march"]),
    _gc_mv("bext", "Ayakta arkaya esneme", "Ayaklarınız omuz genişliğinde açık olsun. Ellerinizi belinizin arkasına koyun ve kalçanızı hafifçe öne iterek, başınızı geriye atmadan gövdenizi rahat ettiğiniz kadar geriye esnetin, sonra doğrulun. Bacağa yayılan ağrı olursa durun.", SV["bext"]),
    _gc_mv("trot", "Oturarak gövde döndürme", "Sandalyeye dik oturun, ayaklarınız yere bassın, kollarınızı göğsünüzde çapraz yapın. Kalçanızı oynatmadan gövdenizi yavaşça sağa çevirin, rahat olan son noktada 2–3 saniye bekleyin, sonra sola çevirin.", SV["ub_trot"]),
    _gc_mv("sitflex", "Oturarak öne eğilme", "Ayaklarınızı biraz açın. Ellerinizi bacaklarınızdan aşağı kaydırarak gövdenizi yavaşça öne eğin; birkaç nefes bekleyip ellerinizden destek alarak, yavaşça doğrulun.", SV["sitflex"]),
])

# Zihin kartları (seansın sonunda sırayla)
GC_MIND = [
    "Ağrı bir alarmdır. Alarmın sesinin yüksekliği her zaman hasarın büyüklüğünü göstermez.",
    "Boyun ve bel ağrılarının çoğunda hareket etmek güvenlidir. Az ve düzenli başlamak iyi bir yoldur.",
    "Ağrısı olmayan birçok kişinin MR'ında da diskte aşınma ve taşma görülür. Görüntü, ağrının hikâyesinin yalnızca bir parçasıdır.",
    "Kötü bir günde bırakmak yerine azaltın. Küçük ama düzenli adımları sürdürmek, büyük ama seyrek adımlardan daha kolaydır.",
    "Stres yükü artırabilir; yükü azaltmak da öğrenilebilen bir beceridir. Bugünkü birkaç dakika bunun bir parçası.",
    "Gerginliği fark etmek, onu bırakmanın ilk adımıdır. Gün içinde omuzlarınızı, çenenizi ve nefesinizi bir kez daha yoklayın.",
]

# 14 bilim kartı (her taş bir kart açar). (başlık, metin, kanıt düzeyi sınıfı, etiket, kaynak notu)
GC_CARDS = [
    ("Omzunuz stresi duyar", "Almanya'da 102 kişiyle (migreni olan ve olmayan) yapılan bir çalışmada, zihinsel stres görevleri sırasında tüm gruplarda trapez kasının etkinliği dinlenmeye göre arttı. Başka bir çalışmada stres sırasında kasın kısa gevşeme araları da azaldı. Bu, stresin kaslara yansıyabildiğini gösteriyor; tek başına ağrıya yol açtığını kanıtlamaz.", "lv2", "Laboratuvar çalışmaları", "Luedtke ve ark., 2018; Wijsman ve ark., 2010"),
    ("İlk boyun ağrısının ipuçları", "İlk kez boyun ağrısı yaşayanlara bakan 10 çalışmayı inceleyen bir sistematik derlemede en güçlü risk etkenleri psikososyaldi: çökkün ruh hâli, yüksek rol çatışması ve kişinin kaslarını gergin hissetmesi. Fiziksel etkenler arasında en sık bildirilen, uzun süre zorlayıcı ya da aynı duruşta çalışmaktı.", "lv2", "Gözlem çalışmaları", "Kim ve ark., 2018"),
    ("Çene ve stres", "Stresle diş sıkma arasındaki ilişkiye bakan çalışmaları birleştiren bir sistematik derlemede, stresi olanlarda bruksizm olasılığı yaklaşık iki kat yüksekti; ancak kanıtın kesinliği düşük ve çalışmalar gündüz ve uyku sırasındaki diş sıkmayı ayırmıyor. Genel bir öneri olarak: dişler dinlenirken birbirine değmemeli.", "lv2", "Gözlem çalışmaları", "Chemelo ve ark., 2020"),
    ("Başı saran bant", "Gerilim tipi baş ağrısı çok yaygındır. İngiltere'nin ulusal sağlık hizmeti NHS, sık nedenleri arasında stresi ve uyku sorunlarını sayıyor. The Migraine Trust'a göre baş ağrısıyla birlikte boyun ya da omuz kasları da ağrıyabilir.", "lv2", "Hasta bilgilendirme kaynakları", "NHS; The Migraine Trust"),
    ("Bel ağrısı neden uzar?", "Bel ağrısının kronikleşmesini ileriye dönük izleyen çalışmaları değerlendiren bir sistematik derlemede en tutarlı bulgu, ruhsal sıkıntı ve çökkün ruh hâlinin ağrının sürmesini ve yeti kaybını öngörmesiydi. Ağrıyı felaket gibi yorumlamanın rolü için kanıt zayıftı.", "lv2", "Gözlem çalışmaları", "Pincus ve ark., 2002"),
    ("Stres ve bir yıl sonraki bel ağrısı", "Danimarka'da 19 hastanede çalışan 1.944 sağlık çalışanında, yüksek stres bildirenlerin bir yıl sonra daha yüksek bel ağrısı puanı bildirme olasılığı yaklaşık iki kat yüksekti. Buna karşılık iş yerindeki psikososyal etkenler (iş yükü, iş üzerinde söz hakkı, destek, iş stresi gibi) ile kronik bel ağrısı arasındaki ilişkiyi inceleyen 20 yayınlık 2024 tarihli bir meta-analiz ilişki bulmadı; kanıtın kesinliği çok düşüktü. İki çalışma farklı şeyleri ölçtüğü için birebir karşılaştırılamaz; tablo karışık.", "lv4", "Karışık kanıt", "Vinstrup ve ark., 2020; Jahn ve ark., 2024"),
    ("Uyku ve ağrı", "Uyku ve ağrı birbirini etkiler. 2005'ten sonraki çalışmaları değerlendiren bir derlemeye göre uyku sorunları sonraki ağrıyı, ağrının sonraki uykuyu öngördüğünden daha güçlü öngörüyor. Uykuya dikkat etmek bu yüzden ağrı için de değerli olabilir.", "lv2", "Gözlem ve deney çalışmaları", "Finan ve ark., 2013"),
    ("Uzun nefes vermek", "Stanford araştırmacılarının internet üzerinden yürüttüğü bir çalışmada 108 kişi bir ay boyunca her gün 5 dakika dört yöntemden birini uyguladı. Burundan iki kez alıp ağızdan uzun vermeye dayanan döngüsel iç çekiş, olumlu duyguları farkındalık meditasyonundan daha çok artırdı ve giyilebilir cihazla ölçülen solunum hızını düşürdü. Seanstaki nefes adımı bunun kısa bir uyarlaması; ağrı üzerindeki etkisi ayrıca sınanmadı.", "lv3", "Randomize çalışma", "Balban ve ark., 2023"),
    ("Sık ve bırak", "Kasları önce sıkıp sonra bırakmaya dayanan kas gevşetme yöntemini inceleyen 46 çalışmalık bir sistematik derlemede stres için 24, kaygı için 21 çalışma yararı destekledi; sonuçlar bir meta-analizle birleştirilmedi. Seanstaki omuz adımı bu yöntemden uyarlandı.", "lv3", "Sistematik derleme", "Muhammad Khir ve ark., 2024"),
    ("Boyun için hareket", "Amerikan Fizyoterapi Derneği Ortopedi Bölümü'nün 2017 boyun ağrısı kılavuzu, ağrının tipine göre hareket açıklığı, kürek kemiği ve kol güçlendirme, dayanıklılık ve koordinasyon egzersizlerini öneriyor. Seanstaki boyun hareketleri bu tür egzersizlerden seçildi.", "lv1", "Kılavuz önerisi", "Blanpied ve ark., 2017"),
    ("Bel için hareket", "Uzun süren bel ağrısında egzersizi inceleyen Cochrane derlemesine göre egzersiz yapanların ağrısı tedavi sonrasındaki ilk değerlendirmede, tedavi almayan, olağan bakım ya da plasebo alanlara göre 100 üzerinden ortalama 15 puan daha azdı (kanıt orta kesinlikte).", "lv1", "Cochrane derlemesi", "Hayden ve ark., 2021"),
    ("Ağrıyı anlamak", "Ağrının sinir sistemindeki işleyişini anlatan eğitimi inceleyen 12 randomize çalışmalık bir derlemede ağrı ve yeti kaybı üzerindeki etki küçüktü ve klinik açıdan önemi sınırlıydı; hareket korkusunda ise kısa vadede klinik açıdan anlamlı bir azalma görüldü.", "lv3", "Sistematik derleme", "Watson ve ark., 2019"),
    ("Farkındalık ve bel ağrısı", "ABD'de uzun süren bel ağrısı olan 342 yetişkinle yapılan bir çalışmada 8 haftalık farkındalık temelli stres azaltma (meditasyon ve yoga) ve bilişsel davranışçı terapi, olağan bakıma göre 26. haftada ağrıda ve günlük işlevde daha fazla iyileşme sağladı; iki yöntem arasında fark yoktu.", "lv3", "Randomize çalışma", "Cherkin ve ark., 2016"),
    ("Düşünce, duygu ve hareket bir arada", "Avustralya'da 492 kişiyle yapılan RESTORE çalışmasında, ağrıyla ilgili düşünce, duygu ve hareket alışkanlıklarını kişiye özel ele alan bilişsel fonksiyonel terapi (12 haftada en fazla 7 seans ve 26. haftada bir pekiştirme seansı), uzun süren bel ağrısında yeti kaybını ve ağrıyı olağan bakıma göre azalttı; yarar 3 yıl sonra da büyük ölçüde sürüyordu. Ağrıyı tehlikesiz beyin süreçleri olarak yeniden yorumlamaya odaklanan başka bir yöntemi deneyen, hafif-orta düzeyde uzun süren bel ağrısı olan 151 kişilik bir çalışmada da 4 haftalık tedaviden sonra bu tedaviyi alanların %66'sı ağrısız ya da neredeyse ağrısızdı (plasebo grubunda %20, olağan bakımda %10); ancak bu tek bir çalışma.", "lv3", "Randomize çalışmalar", "Kent ve ark., 2023; Hancock ve ark., 2025; Ashar ve ark., 2022"),
]
GC_MIND_SPANS = "".join(f'<span data-k="m{i}">{t}</span>' for i, t in enumerate(GC_MIND))
GC_LVNAME = {"lv1": "En sağlam", "lv2": "Tutarlı ilişki", "lv3": "Umut verici", "lv4": "Karışık", "lv5": "Sınanmadı"}
def _gc_cards():
    return "\n".join(
        f'<article data-n="{i + 1}" id="kart-{i + 1}"><span class="bdg {lv}">{lab}</span><h3>{t}</h3>'
        f'<p class="lock">Bir seans sonra açılır.</p><p>{p}</p><p class="src">{s}</p></article>'
        for i, (t, p, lv, lab, s) in enumerate(GC_CARDS))

GC_COMPASS = [
    ("lv1", "En sağlam", ["Uzun süren bel ağrısında egzersiz (Cochrane; kanıt orta kesinlikte)", "Boyun ağrısında egzersiz (kılavuz önerileri)", "Boyun ve bel ağrısında hareketli kalmak"], "Kılavuzların önerdiği yaklaşımlar."),
    ("lv2", "Tutarlı ilişki", ["Ruhsal sıkıntı ve çökkün ruh hâli ile bel ağrısının uzaması", "Psikososyal etkenler ile ilk boyun ağrısı", "Uyku sorunları ile sonraki ağrı", "Stres ile diş sıkma (kanıtın kesinliği düşük)"], "Gözlem çalışmaları: ilişki, neden-sonuç demek değildir."),
    ("lv3", "Umut verici", ["Bilişsel fonksiyonel terapi (büyük bir çalışma, 3 yıl izlem)", "Farkındalık temelli stres azaltma", "Ağrıyı yeniden işleme terapisi (tek çalışma)", "Döngüsel iç çekiş (ruh hâli için; ağrı için sınanmadı)"], "İyi sonuçlar var, ama kanıt henüz sınırlı."),
    ("lv4", "Karışık", ["Stres ve bel ağrısı: bazı çalışmalar ilişki buluyor; işle ilgili etkenlere bakan bir meta-analiz kronik bel ağrısıyla ilişki bulmadı"], "Çalışmalar farklı sonuçlar veriyor."),
    ("lv5", "Sınanmadı", ["Bu seansın bütünü", "Gün içi çanta kontrolü"], "Ayrı ayrı araştırılmış yöntemlerden uyarlandı."),
]
def _gc_compass():
    return "\n".join(
        f'<article class="{lv}"><span class="bdg">{n}</span><ul>' + "".join(f"<li>{x}</li>" for x in items) + f'</ul><p>{note}</p></article>'
        for lv, n, items, note in GC_COMPASS)

GC_FAQ = [
    ("Ağrımın nedeni stres mi?", "Çoğu zaman tek bir neden yoktur. Boyun ve bel ağrısında duruş, yük, uyku, hareketsizlik ve ruhsal yük birlikte rol oynayabilir. Stres bunlardan biridir; ağrınız ister stresle ilişkili olsun ister olmasın, gerçektir. Yeni ya da farklı bir ağrıyı hekiminize gösterin."),
    ("Bu seans ağrımı geçirir mi?", "Bunu vaat edemeyiz. Seans, ayrı ayrı araştırılmış yöntemlerden (nefes, kas gevşetme, egzersiz, ağrı eğitimi) uyarlandı, ama bütün olarak sınanmadı. Amacı gerginliği fark edip azaltmanıza ve hareketi günlük bir alışkanlığa dönüştürmenize yardımcı olmak."),
    ("Her gün mü yapmalıyım?", "Günde bir kez yeterli; gün içindeki kısa çanta kontrolleriyle birleştirebilirsiniz. Boyun ya da bel ağrısı rehberlerimizdeki egzersizleri de programınıza ekleyebilirsiniz."),
    ("Hareket sırasında ağrım artarsa ne yapmalıyım?", "Hafif bir rahatsızlık olağan olabilir. Ağrı belirgin artıyorsa hareketi küçültün ya da o adımı atlayın. Ertesi gün geçmeyen ya da giderek artan ağrıda bir fizyoterapiste ya da hekime danışın. Egzersizde ağrı trafik ışığı da yol gösterebilir."),
    ("Psikolojik destek almalı mıyım?", "Stres, kaygı ya da çökkünlük günlük hayatınızı zorluyorsa bir uzmanla konuşmak iyi gelebilir. Bu, ağrınızın “psikolojik” olduğu anlamına gelmez: Uzun süren bel ağrısında düşünceleri, duyguları ve hareketi birlikte ele alan yöntemlerle iyi sonuçlar alan çalışmalar var."),
]

GC_SRC = [
    "Luedtke K, Mehnert J, May A. " + ext("https://doi.org/10.1186/s10194-018-0851-5", "Altered muscle activity during rest and during mental or physical activity is not a trait symptom of migraine – a neck muscle EMG study") + ". J Headache Pain. 2018;19:26.",
    "Wijsman J, Grundlehner B, Penders J, Hermens H. " + ext("https://research.utwente.nl/en/publications/trapezius-muscle-emg-as-predictor-of-mental-stress-2/", "Trapezius muscle EMG as predictor of mental stress") + ". Wireless Health 2010. ACM; 2010:155–163.",
    "Kim R, Wiest C, Clark K, Cook C, Horn M. " + ext("https://scholars.duke.edu/individual/pub1288335", "Identifying risk factors for first-episode neck pain: a systematic review") + ". Musculoskelet Sci Pract. 2018.",
    "Chemelo VS, et al. " + ext("https://www.frontiersin.org/articles/10.3389/fneur.2020.590779", "Is there association between stress and bruxism? A systematic review and meta-analysis") + ". Front Neurol. 2020;11:590779.",
    "NHS. " + ext("https://www.nhs.uk/conditions/tension-headaches/", "Tension headaches") + ".",
    "The Migraine Trust. " + ext("https://migrainetrust.org/understand-migraine/types-of-migraine/other-headache-disorders/tension-type-headache/", "Tension-type headache") + ".",
    "Pincus T, Burton AK, Vogel S, Field AP. " + ext("https://eprints.hud.ac.uk/id/eprint/2080/", "A systematic review of psychological factors as predictors of chronicity/disability in prospective cohorts of low back pain") + ". Spine. 2002;27(5):E109–E120.",
    "Vinstrup J, Jakobsen MD, Andersen LL. " + ext("https://www.frontiersin.org/articles/10.3389/fpubh.2020.00297/full", "Perceived stress and low-back pain among healthcare workers: a multi-center prospective cohort study") + ". Front Public Health. 2020;8:297.",
    "Jahn A, Andersen JH, Seidler A, Christiansen DH, Dalbøge A. " + ext("https://www.sjweh.fi/article/4165", "Occupational psychosocial exposures and chronic low-back pain: a systematic review and meta-analysis") + ". Scand J Work Environ Health. 2024;50(5):329–340.",
    "Finan PH, Goodin BR, Smith MT. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC4046588", "The association of sleep and pain: an update and a path forward") + ". J Pain. 2013;14(12):1539–1552.",
    "Balban MY, Neri E, Kogon MM, et al. " + ext("https://www.cell.com/cell-reports-medicine/fulltext/S2666-3791(22)00474-8", "Brief structured respiration practices enhance mood and reduce physiological arousal") + ". Cell Rep Med. 2023;4(1):100895.",
    "Muhammad Khir S, Wan Mohd Yunus WMA, Mahmud N, et al. " + ext("https://dovepress.com/efficacy-of-progressive-muscle-relaxation-in-adults-for-stress-anxiety-peer-reviewed-fulltext-article-PRBM", "Efficacy of progressive muscle relaxation in adults for stress, anxiety, and depression: a systematic review") + ". Psychol Res Behav Manag. 2024;17:345–365.",
    SRC_BLANPIED,
    "Hayden JA, Ellis J, Ogilvie R, Malmivaara A, van Tulder MW. " + ext("https://www.cochranelibrary.com/cdsr/doi/10.1002/14651858.CD009790.pub2/full", "Exercise therapy for chronic low back pain") + ". Cochrane Database Syst Rev. 2021;9:CD009790.",
    "Watson JA, Ryan CG, Cooper L, et al. " + ext("https://research.tees.ac.uk/en/publications/pain-neuroscience-education-for-adults-with-chronic-musculoskelet/", "Pain neuroscience education for adults with chronic musculoskeletal pain: a mixed-methods systematic review and meta-analysis") + ". J Pain. 2019;20(10):1140.e1–1140.e22.",
    SRC_BRINJIKJI,
    "Cherkin DC, Sherman KJ, Balderson BH, et al. " + ext("https://read.qxmd.com/read/27002445/effect-of-mindfulness-based-stress-reduction-vs-cognitive-behavioral-therapy-or-usual-care-on-back-pain-and-functional-limitations-in-adults-with-chronic-low-back-pain-a-randomized-clinical-trial", "Effect of mindfulness-based stress reduction vs cognitive behavioral therapy or usual care on back pain and functional limitations in adults with chronic low back pain: a randomized clinical trial") + ". JAMA. 2016;315(12):1240–1249.",
    "Kent P, Haines T, O'Sullivan P, et al. " + ext("https://spiral.imperial.ac.uk/entities/publication/4a72d11b-ed81-46fb-8db8-2adfd10edc0a", "Cognitive functional therapy with or without movement sensor biofeedback versus usual care for chronic, disabling low back pain (RESTORE): a randomised, controlled, three-arm, parallel group, phase 3, clinical trial") + ". Lancet. 2023;401(10391):1866–1877.",
    "Hancock M, et al. RESTORE çalışmasının 3 yıllık izlemi. Lancet Rheumatol. 5 Ağustos 2025. Özet: " + ext("https://www.eurekalert.org/news-releases/1093733", "Macquarie Üniversitesi basın bülteni (EurekAlert)") + ".",
    "Ashar YK, Gordon A, Schubiner H, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC8482298", "Effect of pain reprocessing therapy vs placebo and usual care for patients with chronic back pain: a randomized clinical trial") + ". JAMA Psychiatry. 2022;79(1):13–23.",
    "Guideline Central. " + ext("https://www.guidelinecentral.com/insights/aug-2026-nice-lowbackpainsciaticaover16-guideline-spotlight/", "Aug 2026 NICE guideline spotlight: low back pain and sciatica in over 16s") + ". NICE NG59 Temmuz 2026 güncellemesinin özeti.",
]

GC_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <div class="k-hero">
      <div>
        <p class="eyebrow">Kendine iyi bak · Boyun, bel ve stres</p>
        <h1>Görünmez Çanta</h1>
        <p class="k-sub">Stresin boyna ve bele bindirdiği yükü hafifletmek için 6 dakika</p>
        <p class="lede">Zor bir günün sonunda omuzlarınız kulaklarınıza yaklaşmış, dişleriniz kenetlenmiş, beliniz kaskatı olabilir. Sanki sırtınızda görünmez bir çanta taşıyorsunuz ve gün boyu içine taş ekleniyor. Bu çanta ağrının tek nedeni değildir; ama ağrıyı daha ağır hissettirebilir. Görünmez Çanta, bu yükü fark etmenin ve her gün birkaç dakikada biraz hafifletmenin bir yolu.</p>
        <p class="soft">Fizyoterapiden, ağrı biliminden ve stres araştırmalarından gelen bulguları bir araya getirdik. Neyin araştırmayla desteklendiğini, neyin bizim uyarlamamız olduğunu her adımda açıkça yazıyoruz. Seansın bütünü ayrı bir çalışmada sınanmadı.</p>
        <div class="controls">
          <a class="cta" href="#seans">6 dakikalık seansa başla</a>
          <a class="cta ghost" href="#harita">Çantanızda ne var?</a>
        </div>
        <p class="meta">Son güncelleme: 1 Aralık 2026</p>
      </div>
      {GC_HERO_ART}
    </div>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>102 kişi</b><span>Zihinsel stres görevlerinde, migreni olan ve olmayan tüm gruplarda omuzdan enseye uzanan trapez kası daha çok kasıldı</span></div>
        <div class="stat"><b>1.944 kişi</b><span>Yüksek stres bildiren sağlık çalışanlarının bir yıl sonra daha yüksek bel ağrısı puanı bildirme olasılığı yaklaşık iki kat yüksekti (gözlem çalışması)</span></div>
        <div class="stat"><b>~2 kat</b><span>Stresi olanlarda diş sıkma olasılığı (sistematik derleme; kanıtın kesinliği düşük)</span></div>
        <div class="stat"><b>3 yıl</b><span>Ağrıyla ilgili düşünce, duygu ve hareketi birlikte ele alan, en fazla 7 seanslık programın bel ağrısındaki yararının sürdüğü süre (492 kişi)</span></div>
      </div>
      {g_toc([("harita", "Çantanızda ne var?"), ("seans", "6 dakikalık seans"), ("taslar", "14 taş, 14 bilim kartı"), ("kontrol", "Gün içinde çanta kontrolü"), ("pusula", "Kanıt pusulası"), ("sss", "Sık sorulan sorular"), ("uyari", "Uyarı işaretleri")])}
    </div>
  </section>

  <section id="harita">
    <div class="wrap">
      <p class="eyebrow">1. adım</p>
      <h2>Çantanızda ne var?</h2>
      <p class="soft">Yükün en çok nerede toplandığını bilmek, neye odaklanacağınızı kolaylaştırır. Son günlerde gerginlik, sıkışma ya da ağrı hissettiğiniz yerleri seçin; birden fazla seçebilirsiniz. Her seçimde bunun neden önemli olduğunu ve ilgili rehberi göreceksiniz.</p>
      <div class="tool gc-map" id="gc-map">
        <div class="gc-body">{GC_BODY_SVG}</div>
        <div>
          <p class="k-q">Yükü nerede taşıyorsunuz?</p>
          <div class="gc-chips" role="group" aria-label="Bölgeler">{GC_CHIPS}</div>
          <div class="gc-why" id="gc-why" aria-live="polite">
            {_gc_why()}
          </div>
          <div class="gc-path" id="gc-path" aria-live="polite"><span id="gc-path-t">Seçtikçe size uygun yol burada belirecek.</span></div>
        </div>
      </div>
    </div>
  </section>

  <section id="seans">
    <div class="wrap">
      <p class="eyebrow">2. adım</p>
      <h2>Çantayı boşaltma seansı</h2>
      <p class="soft">Yaklaşık 6 dakika. Önce nasıl olduğunuza bakın ve yolunuzu seçin; sonra nefes, çene, omuz ve hareket adımlarından sırayla geçin, en sonda bir düşünceyle bitirin. Sesi açarsanız rehber her adımı söyler.</p>
      <div class="callout"><p><strong>Başlamadan önce.</strong> Yeni bir yaralanma, düşme ya da kaza sonrası ağrınız varsa ya da ağrıyla birlikte kol veya bacakta uyuşma ya da güç kaybı varsa önce bir hekime görünün. Hareketler ağrınızı belirgin artırmamalı; keskin ağrı, baş dönmesi ya da uyuşma olursa durun. <a href="egzersizde-agri.html">Egzersizde ağrı trafik ışığı →</a></p></div>
      <div class="tool k-tool gc-tool" id="gc">
        <ol class="k-steps" aria-hidden="true">
          <li data-s="in">Giriş</li><li data-s="nefes">Nefes</li><li data-s="cene">Çene</li><li data-s="omuz">Omuzlar</li><li data-s="hareket">Hareket</li><li data-s="mind">Zihin</li><li data-s="out">Çıkış</li>
        </ol>

        <div class="k-v" data-v="in">
          <p class="kk">Giriş</p>
          <h3 tabindex="-1">Şu an nasılsınız?</h3>
          <p class="soft">0 ile 10 arasında puanlayın. Doğru ya da yanlış cevap yok; yalnızca şu anı fark ediyoruz.</p>
          <div class="k-sl" id="gc-sl-in">
            <div class="r"><p>Boynum ve omuzlarım gergin <small>0 gevşek · 10 çok gergin</small></p><output>5</output><input type="range" min="0" max="10" step="1" value="5" aria-label="Boynum ve omuzlarım gergin"></div>
            <div class="r"><p>Belim gergin ya da ağrılı <small>0 hiç · 10 çok</small></p><output>5</output><input type="range" min="0" max="10" step="1" value="5" aria-label="Belim gergin ya da ağrılı"></div>
            <div class="r"><p>Stres düzeyim <small>0 sakin · 10 çok yüksek</small></p><output>5</output><input type="range" min="0" max="10" step="1" value="5" aria-label="Stres düzeyim"></div>
          </div>
          <p class="gc-lbl">Yol</p>
          <div class="seg" role="group" aria-label="Yol" id="gc-path-seg">
            <button type="button" data-v="boyun" aria-pressed="true">Boyun</button>
            <button type="button" data-v="bel" aria-pressed="false">Bel</button>
            <button type="button" data-v="ikisi" aria-pressed="false">İkisi birden</button>
          </div>
          <p class="gc-lbl">Pozisyon</p>
          <div class="seg" role="group" aria-label="Pozisyon" id="gc-pos">
            <button type="button" data-v="std" aria-pressed="true">Ayakta</button>
            <button type="button" data-v="sit" aria-pressed="false">Oturarak</button>
          </div>
          <div class="k-rec" id="gc-rec" aria-live="polite"></div>
          <div class="controls" style="margin-top:16px"><button type="button" class="cta" id="gc-go">Seansı başlat · 6 dakika</button></div>
          <label class="snd"><input type="checkbox" id="gc-voice" checked> Sesli rehber</label>
        </div>

        <div class="k-v" data-v="run" hidden>
          <div class="k-door">
            <div class="k-stage gc-stage" id="gc-stage"></div>
            <div>
              <p class="kk" id="gc-kk"></p>
              <h3 tabindex="-1" id="gc-title"></h3>
              <p class="gc-ph" id="gc-ph" aria-live="polite"></p>
              <p class="soft" id="gc-cue"></p>
              <div class="k-mid">
                <div class="ws-ring"><svg viewBox="0 0 132 132" aria-hidden="true"><circle class="bg" cx="66" cy="66" r="58"/><circle class="fg" id="gc-arc" cx="66" cy="66" r="58" stroke-dasharray="364.4" stroke-dashoffset="0"/></svg><b id="gc-time">0:00</b></div>
              </div>
              <div class="controls"><button type="button" class="cta" id="gc-pause">Duraklat</button><button type="button" class="cta ghost" data-act="skip">Sonraki adım</button></div>
            </div>
          </div>
        </div>

        <div class="k-v" data-v="mind" hidden>
          <p class="kk">Zihin</p>
          <h3 tabindex="-1">Bir düşünce</h3>
          <div class="gc-card"><blockquote id="gc-thought"></blockquote></div>
          <p class="gc-note">Okuyun ve üç uzun nefes boyunca üzerinde durun.</p>
          <div class="controls" style="margin-top:14px"><button type="button" class="cta" data-act="toout">Devam</button></div>
        </div>

        <div class="k-v" data-v="out" hidden>
          <p class="kk">Çıkış</p>
          <h3 tabindex="-1">Şimdi nasılsınız?</h3>
          <p class="soft">Aynı üç soruyu yeniden puanlayın.</p>
          <div class="k-sl" id="gc-sl-out">
            <div class="r"><p>Boynum ve omuzlarım gergin <small>0 gevşek · 10 çok gergin</small></p><output>5</output><input type="range" min="0" max="10" step="1" value="5" aria-label="Boynum ve omuzlarım gergin"></div>
            <div class="r"><p>Belim gergin ya da ağrılı <small>0 hiç · 10 çok</small></p><output>5</output><input type="range" min="0" max="10" step="1" value="5" aria-label="Belim gergin ya da ağrılı"></div>
            <div class="r"><p>Stres düzeyim <small>0 sakin · 10 çok yüksek</small></p><output>5</output><input type="range" min="0" max="10" step="1" value="5" aria-label="Stres düzeyim"></div>
          </div>
          <div class="controls" style="margin-top:14px"><button type="button" class="cta" id="gc-done">Sonucu gör</button></div>
          <div id="gc-result" hidden>
            <div class="k-res gc-res" id="gc-res"></div>
            <p class="k-final" id="gc-final"></p>
            <p class="gc-unlock" id="gc-unlock"></p>
            <div class="gc-acts">
              <button type="button" class="cta ghost" data-act="again">Yeniden başla</button>
              <button type="button" class="cta ghost" data-act="ics">Yarın için takvime ekle</button>
            </div>
          </div>
          <div class="k-hist">
            <div><h4>Son seanslarınız</h4><ul id="gc-hist"></ul></div>
            <div><h4>Kayıtlar</h4><p class="k-small">Kayıtlar yalnızca bu cihazda, tarayıcınızda tutulur; hiçbir yere gönderilmez.</p><button type="button" class="lnk" data-act="reset">Tüm kayıtları sil</button></div>
          </div>
        </div>

        <div class="gc-s" hidden>
          {GC_MOVES}
          <span data-k="st_nefes">Adım 1 · Nefes</span><span data-k="st_cene">Adım 2 · Çene</span><span data-k="st_omuz">Adım 3 · Omuzlar</span><span data-k="st_mv">Adım 4 · Hareket</span>
          <span data-k="in1">Burundan alın</span><span data-k="in2">Bir kez daha</span><span data-k="out">Ağızdan uzun verin</span>
          <span data-k="sq">Kaldırın ve sıkın</span><span data-k="rl">Bırakın, farkı hissedin</span>
          <span data-k="sq_s">Sıkın</span><span data-k="rl_s">Bırakın</span>
          <span data-k="other">Şimdi diğer taraf</span>
          <span data-k="sitdown">Şimdi bir sandalyeye oturun.</span>
          <span data-k="pause">Duraklat</span><span data-k="resume">Devam et</span>
          <span data-k="rec_lab">Öneri:</span>
          <span data-k="rec_boyun">Boynunuz ve omuzlarınız daha gergin görünüyor; boyun yolu uygun olabilir.</span>
          <span data-k="rec_bel">Beliniz daha çok zorluyor görünüyor; bel yolu uygun olabilir.</span>
          <span data-k="rec_ikisi">Boynunuz ve beliniz benzer düzeyde gergin; ikisi birden yolu uygun olabilir.</span>
          <span data-k="rec_note">Bu bir öneri, kural değil; yolu siz seçersiniz.</span>
          <span data-k="mind_in">Son adım: bir düşünce.</span>
          <span data-k="done_say">Seans tamam. Şimdi nasıl olduğunuza bakalım.</span>
          {GC_MIND_SPANS}
          <span data-k="r1">Boyun</span><span data-k="r2">Bel</span><span data-k="r3">Stres</span>
          <span data-k="same">aynı</span>
          <span data-k="f_better">Çantanız biraz hafifledi. Bunu yarın da yapmak, kazancı alışkanlığa çevirmenin en kolay yolu.</span>
          <span data-k="f_same">Bugün fark azdı; bu da bir bilgi. Birkaç düzenli günden sonra yeniden bakın.</span>
          <span data-k="f_worse">Puanınız arttıysa yarın hareketlerin daha küçüğünü deneyin ya da yalnızca nefes ve çene adımlarını yapın. Ağrı artmaya devam ederse bir fizyoterapiste ya da hekime danışın.</span>
          <span data-k="u_new">Bir taş daha bırakıldı: {{n}}/14. Yeni bilim kartı açıldı:</span>
          <span data-k="u_same">Bugünün taşı zaten bırakılmıştı; yarın yeni bir kart açılacak.</span>
          <span data-k="u_full">14 taşın hepsi bırakıldı. Kartların hepsi açık; seansa dilediğiniz kadar devam edebilirsiniz.</span>
          <span data-k="p_boyun">Boyun</span><span data-k="p_bel">Bel</span><span data-k="p_ikisi">İkisi birden</span>
          <span data-k="h_none">Henüz kayıtlı bir seansınız yok.</span>
          <span data-k="reset_q">Tüm seans ve kontrol kayıtlarınız bu cihazdan silinsin mi?</span>
          <span data-k="path_boyun">Yükünüz en çok baş, çene, boyun ya da omuzlarda toplanıyor görünüyor. Önerilen yol: <b>Boyun</b>.</span>
          <span data-k="path_bel">Yükünüz en çok belde toplanıyor görünüyor. Önerilen yol: <b>Bel</b>.</span>
          <span data-k="path_ikisi">Yükünüz hem boyun-omuz bölgesinde hem belde. Önerilen yol: <b>İkisi birden</b>.</span>
          <span data-k="path_gen">Seçtikleriniz bedenin belirli bir bölgesine işaret etmiyor; boyun yoluyla başlayabilirsiniz.</span>
          <span data-k="path_go">Bu yolla seansa geç</span>
          <span data-k="ics_t">Görünmez Çanta: 6 dakika</span>
          <span data-k="ics_d">Çantayı boşaltma seansı</span>
          <span data-k="k_count">kontrol</span>
          <span data-k="ban">Çanta kontrolü zamanı: omuzlar, çene, nefes.</span>
          <span data-k="wd">Pzt,Sal,Çar,Per,Cum,Cmt,Paz</span>
          <span data-k="all_show">Tümünü göster</span><span data-k="all_hide">Yalnızca açılanları göster</span>
        </div>
      </div>
    </div>
  </section>

  <section id="taslar">
    <div class="wrap">
      <p class="eyebrow">3. adım</p>
      <h2>14 taş, 14 bilim kartı</h2>
      <p class="soft">Seansı yaptığınız her gün çantadan bir taş çıkıyor ve yeni bir bilim kartı açılıyor. Kartlarda stresin boyna ve bele nasıl yansıyabildiğini ve neyin işe yaradığını anlatan çalışmalar var. Hepsini hemen okumak isterseniz “Tümünü göster”e dokunun.</p>
      <div class="gc-stones">
        {GC_BIG_BAG}
        <div>
          <p class="gc-count"><span id="gc-done-n">0</span>/14<small>taş bırakıldı</small></p>
          <p class="soft">Her gün bir taş: Aynı gün içindeki ikinci seans yeni bir taş çıkarmaz, ama gerginliğinizi yine azaltabilir. Kaçırdığınız bir gün sorun değil; kaldığınız yerden devam edin.</p>
          <button type="button" class="cta ghost" id="gc-all">Tümünü göster</button>
        </div>
      </div>
      <div class="gc-cards" id="gc-cards">
        {_gc_cards()}
      </div>
    </div>
  </section>

  <section id="kontrol">
    <div class="wrap">
      <p class="eyebrow">4. adım</p>
      <h2>Gün içinde çanta kontrolü</h2>
      <p class="soft">Taşlar gün boyu sessizce birikir. Gün içinde arada bir yapılan 10 saniyelik bir kontrol, onları birikmeden fark etmenize yardımcı olabilir.</p>
      <div class="tool gc-chk" id="gc-chk">
        <div>
          <p class="k-q">Şimdi bir yoklayın</p>
          <div class="gc-tog" id="gc-tog">
            <button type="button" aria-pressed="false">Omuzlarımı indirdim</button>
            <button type="button" aria-pressed="false">Dişlerimi ayırdım, çenemi gevşettim</button>
            <button type="button" aria-pressed="false">Bir kez uzun nefes verdim</button>
          </div>
          <button type="button" class="cta" id="gc-chk-go">Kontrol ettim</button>
          <p class="gc-lbl">Hatırlatıcı</p>
          <div class="seg" role="group" aria-label="Hatırlatıcı" id="gc-rem">
            <button type="button" data-v="0" aria-pressed="true">Kapalı</button>
            <button type="button" data-v="45" aria-pressed="false">45 dk</button>
            <button type="button" data-v="60" aria-pressed="false">60 dk</button>
            <button type="button" data-v="90" aria-pressed="false">90 dk</button>
          </div>
          <p class="gc-note">Hatırlatıcı yalnızca bu sayfa açıkken çalışır; sesli rehber açıksa kısa bir ses de çıkar.</p>
        </div>
        <div>
          <p class="gc-today"><span id="gc-today-n">0</span><small>kontrol bugün</small></p>
          <div class="gc-week" id="gc-week" aria-hidden="true"></div>
          <div class="gc-wl" id="gc-wl" aria-hidden="true"></div>
          <p class="gc-note">Bu kontrol, tek tek araştırılmış yöntemlerden (kas gevşetme, nefes, çenenin dinlenme pozisyonu) uyarlandı; gün içi hatırlatıcı olarak bir çalışmada sınanmadı.</p>
        </div>
      </div>
    </div>
  </section>
  <div class="gc-ban" id="gc-ban" role="status" hidden><span id="gc-ban-t"></span><button type="button" class="cta" id="gc-ban-ok">Tamam</button></div>

  <section id="pusula">
    <div class="wrap">
      <p class="eyebrow">Kanıt pusulası</p>
      <h2>Ne biliyoruz, ne bilmiyoruz?</h2>
      <p class="soft">Bu sayfadaki fikirlerin arkasındaki kanıtın gücü aynı değil. Hepsini aynı kefeye koymamak için beş grupta topladık.</p>
      <div class="gc-comp">
        {_gc_compass()}
      </div>
      <div class="callout"><p>İngiltere'nin ulusal sağlık kılavuzu kurumu NICE, Temmuz 2026'da bel ağrısında psikolojik tedavilere ilişkin önerilerini, dayandığı kanıtın bir kısmı sonradan geri çekildiği için kılavuzdan çıkardı ve yerine yeni bir öneri yapmadı. Bu, psikolojik desteğin işe yaramadığı anlamına gelmez; ayrıntılar <a href="bel-agrisi.html#tedavi">bel ağrısı rehberinde</a>.</p></div>
      <p class="soft" style="margin-top:18px">Okumaya devam etmek isterseniz: <a href="stres-boyun-bel.html">Stres, boyun ve bel ağrısı rehberi →</a></p>
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(GC_FAQ)}
    </div>
  </section>

  <section id="uyari">
    <div class="wrap">
      <h2>Ne zaman hemen başvurmalı?</h2>
      <p class="soft">Boyun ve bel ağrısı çoğunlukla zararsızdır. Aşağıdaki durumlar ise başka bir soruna ya da acil bir duruma işaret edebilir.</p>
      <p class="soft"><strong>Hemen 112'yi arayın ya da acil servise gidin:</strong></p>
      <ul class="dots redflags">
        <li>Yüzde kayma ya da bir kolda veya bacakta ani başlayan güçsüzlük ya da uyuşma</li>
        <li>İdrar yapamama ya da tutamama, dışkı kaçırma; kasık, makat ya da uyluk iç yüzünde uyuşma</li>
        <li>Ani başlayan, hayatınızın en şiddetli baş ağrısı</li>
        <li>Ateşle birlikte ense sertliği</li>
        <li>Ani başlayan baş dönmesi, çift görme, konuşma ya da yutma güçlüğü</li>
        <li>Boyun ya da çene ağrısına göğüs ağrısı, nefes darlığı ya da terleme eşlik ediyorsa</li>
        <li>Karın ağrısıyla birlikte ani başlayan çok şiddetli bel ağrısı</li>
        <li>Kendinize zarar verme düşünceleri ya da yoğun umutsuzluk</li>
      </ul>
      <p class="soft"><strong>Beklemeden bir hekime başvurun:</strong></p>
      <ul class="dots redflags">
        <li>Kollarda ya da bacaklarda giderek artan güç kaybı, ellerde beceriksizlik, yürürken dengesizlik</li>
        <li>Trafik kazası, düşme ya da darbeden sonra başlayan ağrı</li>
        <li>Ateş, titreme, nedensiz kilo kaybı ya da kanser öyküsüyle birlikte ağrı</li>
        <li>Dinlenmekle geçmeyen, giderek artan şiddetli gece ağrısı</li>
      </ul>
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(GC_SRC)}
    </div>
  </section>
</main>'''

GC_JS = r'''<script>
(function(){
  var root = document.getElementById('gc'); if (!root) return;
  var S = {}; root.querySelectorAll('.gc-s [data-k]').forEach(function(e){ S[e.getAttribute('data-k')] = e.innerHTML; });
  var MV = {}; root.querySelectorAll('.gc-s .gc-mv').forEach(function(e){ MV[e.getAttribute('data-id')] = e; });
  var EN = document.documentElement.lang === 'en', LANG = EN ? 'en-GB' : 'tr-TR';
  var $ = function(id){ return document.getElementById(id); };
  var Q = new URLSearchParams(location.search), X = Math.min(60, Math.max(1, +(Q.get('x') || 1)));
  var KEY = 'drihsaneren.canta.v1', snd = $('gc-voice'), ctx = null, lock = null;
''' + WAKE_JS + r'''
  function txt(h){ var d = document.createElement('div'); d.innerHTML = h; return d.textContent; }
  function say(t){ if (!snd.checked || !('speechSynthesis' in window) || X > 1) return; try { var u = new SpeechSynthesisUtterance(txt(t)); u.lang = LANG; u.rate = .92; speechSynthesis.speak(u); } catch (e) {} }
  function hush(){ try { speechSynthesis.cancel(); } catch (e) {} }
  function load(){ var d; try { d = JSON.parse(localStorage.getItem(KEY)); } catch (e) {} d = d && typeof d === 'object' ? d : {}; d.s = d.s || []; d.k = d.k || {}; d.rem = +d.rem || 0; return d; }
  function save(d){ try { d.s = d.s.slice(-120); localStorage.setItem(KEY, JSON.stringify(d)); } catch (e) {} }
  function day(t){ var d = t ? new Date(t) : new Date(); return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2); }
  function days(d){ var u = {}; d.s.forEach(function(x){ u[x.d] = 1; }); return Object.keys(u).sort(); }
  function mmss(s){ s = Math.max(0, Math.ceil(s)); var m = Math.floor(s / 60), r = s % 60; return m + ':' + (r < 10 ? '0' : '') + r; }
  function sliders(id){ return [].slice.call($(id).querySelectorAll('input')); }
  function bindSl(id, fn){ sliders(id).forEach(function(i){ i.addEventListener('input', function(){ i.parentNode.querySelector('output').textContent = i.value; if (fn) fn(); }); }); }
  function vals(id){ return sliders(id).map(function(i){ return +i.value; }); }
  function setVals(id, v){ sliders(id).forEach(function(i, k){ i.value = v[k]; i.parentNode.querySelector('output').textContent = v[k]; }); }
  function segVal(id){ var b = $(id).querySelector('[aria-pressed="true"]'); return b ? b.getAttribute('data-v') : null; }
  function segSet(id, v){ $(id).querySelectorAll('button').forEach(function(b){ b.setAttribute('aria-pressed', String(b.getAttribute('data-v') === v)); }); }
  function segBind(id, fn){ $(id).addEventListener('click', function(e){ var b = e.target.closest('button'); if (!b) return; segSet(id, b.getAttribute('data-v')); if (fn) fn(b.getAttribute('data-v')); }); }

  // ---------- harita
  var map = $('gc-map'), picked = {};
  function mapDraw(){
    map.querySelectorAll('.gc-chips button').forEach(function(b){ b.setAttribute('aria-pressed', String(!!picked[b.getAttribute('data-z')])); });
    map.querySelectorAll('.gc-body .z').forEach(function(z){ z.classList.toggle('on', !!picked[z.getAttribute('data-z')]); });
    map.querySelectorAll('#gc-why article').forEach(function(a){ a.hidden = !picked[a.getAttribute('data-z')]; });
    var any = Object.keys(picked).some(function(k){ return picked[k]; });
    var neck = picked.bas || picked.cene || picked.boyun || picked.omuz, back = picked.bel, key, path;
    if (!any) { $('gc-path-t').innerHTML = map.dataset.empty; return; }
    if (neck && back) { key = 'path_ikisi'; path = 'ikisi'; } else if (back) { key = 'path_bel'; path = 'bel'; } else if (neck) { key = 'path_boyun'; path = 'boyun'; } else { key = 'path_gen'; path = 'boyun'; }
    $('gc-path-t').innerHTML = S[key] + '<br><button type="button" class="cta" data-path="' + path + '">' + S.path_go + '</button>';
  }
  map.dataset.empty = $('gc-path-t').innerHTML;
  map.addEventListener('click', function(e){
    var p = e.target.closest('[data-path]');
    if (p) { segSet('gc-path-seg', p.getAttribute('data-path')); userPath = true; recommend(); root.scrollIntoView({behavior: 'smooth', block: 'start'}); return; }
    var t = e.target.closest('[data-z]'); if (!t) return; var z = t.getAttribute('data-z'); picked[z] = !picked[z]; mapDraw();
  });

  // ---------- görünümler
  var views = {}; root.querySelectorAll('.k-v').forEach(function(v){ views[v.getAttribute('data-v')] = v; });
  var steps = [].slice.call(root.querySelectorAll('.k-steps li')), ORDER = ['in', 'nefes', 'cene', 'omuz', 'hareket', 'mind', 'out'], cur = 'in', stepKey = 'in';
  function show(v, sk){
    cur = v; stepKey = sk || v; for (var k in views) views[k].hidden = k !== v;
    var idx = ORDER.indexOf(stepKey);
    steps.forEach(function(li){ var s = li.getAttribute('data-s'), i = ORDER.indexOf(s); li.classList.toggle('on', s === stepKey); li.classList.toggle('done', i < idx); });
    var h = views[v].querySelector('h3'); if (h) try { h.focus({preventScroll: true}); } catch (e) {}
    var top = root.getBoundingClientRect().top; if (top < 0 || top > innerHeight * .5) root.scrollIntoView({behavior: 'smooth', block: 'start'});
  }

  // ---------- giriş
  var userPath = false;
  function recommend(){
    var v = vals('gc-sl-in'), n = v[0], b = v[1], key, p;
    if (n >= b + 2) { p = 'boyun'; key = 'rec_boyun'; } else if (b >= n + 2) { p = 'bel'; key = 'rec_bel'; } else { p = 'ikisi'; key = 'rec_ikisi'; }
    if (!userPath) segSet('gc-path-seg', p);
    $('gc-rec').innerHTML = '<b>' + S.rec_lab + '</b> ' + S[key] + '<small>' + S.rec_note + '</small>';
  }
  bindSl('gc-sl-in', recommend); bindSl('gc-sl-out');
  segBind('gc-path-seg', function(){ userPath = true; }); segBind('gc-pos');
  recommend();

  // ---------- plan
  var PLANS = {
    boyun: {std: [['nefes', 75], ['cene', 40], ['omuz', 60], ['chin', 35], ['rot', 40], ['side', 40], ['scap', 35]]},
    bel: {std: [['nefes', 75], ['cene', 40], ['omuz', 60], ['walk', 45], ['bext', 35], ['trot', 40], ['sitflex', 30]],
          sit: [['nefes', 75], ['cene', 40], ['omuz', 60], ['walks', 50], ['trot', 45], ['sitflex', 35]]},
    ikisi: {std: [['nefes', 75], ['cene', 40], ['omuz', 60], ['chin', 30], ['rot', 30], ['walk', 40], ['bext', 30], ['trot', 35]],
            sit: [['nefes', 75], ['cene', 40], ['omuz', 60], ['chin', 30], ['rot', 30], ['walks', 40], ['trot', 35], ['sitflex', 30]]}
  };
  PLANS.boyun.sit = PLANS.boyun.std;
  var plan = [], pi = 0, path = 'boyun', pos = 'std', before = [5, 5, 5], el = 0, dur = 0, phase = '', lastSay = '';
  var stage = $('gc-stage'), sitAnnounced = false;
  function stepOf(id){ return id === 'nefes' || id === 'cene' || id === 'omuz' ? id : 'hareket'; }
  function begin(){
    unlockAudio(); path = segVal('gc-path-seg') || 'boyun'; pos = segVal('gc-pos') || 'std';
    plan = (PLANS[path][pos] || PLANS[path].std).slice(); pi = 0; before = vals('gc-sl-in'); sitAnnounced = pos === 'sit';
    enter();
  }
  $('gc-go').addEventListener('click', begin);
  function unlockAudio(){ try { if ('speechSynthesis' in window) speechSynthesis.getVoices(); } catch (e) {} }
  function enter(){
    var id = plan[pi][0], m = MV[id]; dur = plan[pi][1]; el = 0; phase = ''; lastSay = '';
    var sk = stepOf(id);
    $('gc-kk').innerHTML = S[sk === 'hareket' ? 'st_mv' : 'st_' + sk];
    $('gc-title').innerHTML = m.querySelector('h4').innerHTML;
    $('gc-cue').innerHTML = m.querySelector('.c').innerHTML;
    stage.innerHTML = m.querySelector('.f').innerHTML;
    $('gc-ph').textContent = '';
    show('run', sk);
    var pre = '';
    if ((id === 'trot' || id === 'sitflex') && !sitAnnounced) { pre = S.sitdown + ' '; sitAnnounced = true; }
    say(pre + m.querySelector('h4').innerHTML + '. ' + m.querySelector('.c').innerHTML);
    $('gc-pause').textContent = txt(S.pause); draw(); run(tick);
  }
  function draw(){ $('gc-time').textContent = mmss(dur - el); $('gc-arc').style.strokeDashoffset = (364.4 * Math.min(1, el / dur)).toFixed(1); }
  function setPh(t, speak){ if (t === phase) return; phase = t; $('gc-ph').innerHTML = t; if (speak) say(t); }
  function tick(dt){
    el += dt; var id = plan[pi][0];
    if (id === 'nefes') {
      var c = el % 9.4, s;
      if (c < 2.4) { setPh(S.in1); s = .6 + .32 * (c / 2.4); }
      else if (c < 3.4) { setPh(S.in2); s = .92 + .08 * ((c - 2.4) / 1); }
      else { setPh(S.out); s = 1 - .4 * ((c - 3.4) / 6); }
      var o = $('gc-orb'); if (o) o.style.transform = 'scale(' + s.toFixed(3) + ')';
    } else if (id === 'omuz') {
      var k = el % 15, first = el < 15;
      setPh(k < 5 ? S.sq : S.rl);
      if (!first) { var w = k < 5 ? 'sq' : 'rl'; if (lastSay !== w + Math.floor(el / 15)) { lastSay = w + Math.floor(el / 15); say(S[w + '_s']); } }
    } else if (id === 'side') {
      if (el >= dur / 2) setPh(S.other, true);
    }
    if (el >= dur) { el = dur; draw(); halt(); beep(523, .35, .07); setTimeout(next, 900 / X); return; }
    draw();
  }
  function next(){ hush(); pi++; if (pi < plan.length) enter(); else toMind(); }
  var raf = 0, last = 0, running = false, tickFn = null;
  function loop(now){ if (!running) return; var dt = Math.min(.25, (now - last) / 1000) * X; last = now; if (tickFn) tickFn(dt); if (running) raf = requestAnimationFrame(loop); }
  function run(fn){ tickFn = fn; running = true; last = performance.now(); cancelAnimationFrame(raf); raf = requestAnimationFrame(loop); wake(true); }
  function halt(){ running = false; cancelAnimationFrame(raf); wake(false); }
  $('gc-pause').addEventListener('click', function(){
    if (running) { halt(); hush(); this.textContent = txt(S.resume); }
    else if (cur === 'run' && el < dur) { this.textContent = txt(S.pause); run(tick); }
  });
  document.addEventListener('visibilitychange', function(){ if (document.hidden && running) { halt(); hush(); $('gc-pause').textContent = txt(S.resume); } });

  // ---------- zihin
  var MIND = []; for (var mi = 0; S['m' + mi]; mi++) MIND.push(S['m' + mi]);
  function toMind(){
    halt(); var d = load(); var t = MIND[d.s.length % MIND.length];
    $('gc-thought').innerHTML = t; show('mind'); say(S.mind_in + ' ' + t);
  }
  function toOut(){ hush(); setVals('gc-sl-out', before); $('gc-result').hidden = true; show('out'); say(S.done_say); hist(); }

  // ---------- çıkış
  function finish(){
    var after = vals('gc-sl-out'), d = load(), today = day(), had = days(d).indexOf(today) >= 0;
    d.s.push({d: today, t: Date.now(), p: path, b: before, a: after}); save(d);
    var rows = '';
    ['r1', 'r2', 'r3'].forEach(function(r, i){
      var b = before[i], a = after[i], dv = a - b;
      var em = dv === 0 ? '<em>' + S.same + '</em>' : '<em class="' + (dv < 0 ? 'dn' : 'up') + '">' + (dv > 0 ? '+' : '') + dv + '</em>';
      rows += '<div class="row ' + r + '"><span>' + S[r] + '</span><div class="bars"><i class="pre" style="width:' + (b * 10) + '%"></i><i class="post" data-w="' + (a * 10) + '"></i></div><b>' + b + ' → ' + a + em + '</b></div>';
    });
    $('gc-res').innerHTML = rows; $('gc-result').hidden = false;
    setTimeout(function(){ root.querySelectorAll('#gc-res .post').forEach(function(i){ i.style.width = i.getAttribute('data-w') + '%'; }); }, 60);
    var sb = before.reduce(function(a, b){ return a + b; }, 0), sa = after.reduce(function(a, b){ return a + b; }, 0);
    $('gc-final').innerHTML = sa < sb ? S.f_better : sa === sb ? S.f_same : S.f_worse;
    var n = Math.min(14, days(d).length), u = $('gc-unlock');
    if (had) u.innerHTML = S.u_same;
    else if (n >= 14 && days(d).length > 14) u.innerHTML = S.u_full;
    else { var card = $('kart-' + n); u.innerHTML = S.u_new.replace('{n}', n) + ' <a href="#kart-' + n + '"><b>' + (card ? card.querySelector('h3').innerHTML : '') + '</b></a>'; }
    stones(true); hist();
  }
  $('gc-done').addEventListener('click', finish);
  function hist(){
    var d = load(), ul = $('gc-hist'), out = '';
    d.s.slice(-8).reverse().forEach(function(x){
      var dt = new Date(x.t).toLocaleDateString(LANG, {day: 'numeric', month: 'short'});
      out += '<li><span>' + dt + ' · ' + S['p_' + x.p] + '</span><b>' + x.b.join('/') + ' → ' + x.a.join('/') + '</b></li>';
    });
    ul.innerHTML = out || '<li>' + S.h_none + '</li>';
  }
  function ics(){
    var t = new Date(Date.now() + 864e5), p = function(n){ return ('0' + n).slice(-2); };
    var st = t.getFullYear() + p(t.getMonth() + 1) + p(t.getDate()) + 'T' + p(t.getHours()) + p(t.getMinutes()) + '00';
    var e = new Date(t.getTime() + 6e5), en = e.getFullYear() + p(e.getMonth() + 1) + p(e.getDate()) + 'T' + p(e.getHours()) + p(e.getMinutes()) + '00';
    var body = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//drihsaneren.com//canta//TR', 'BEGIN:VEVENT', 'UID:canta-' + Date.now() + '@drihsaneren.com',
      'DTSTAMP:' + new Date().toISOString().replace(/[-:]/g, '').split('.')[0] + 'Z', 'DTSTART:' + st, 'DTEND:' + en,
      'SUMMARY:' + txt(S.ics_t), 'DESCRIPTION:' + txt(S.ics_d) + ' ' + location.href.split('#')[0] + '#seans', 'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
    var a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([body], {type: 'text/calendar'})); a.download = 'gorunmez-canta.ics';
    document.body.appendChild(a); a.click(); setTimeout(function(){ URL.revokeObjectURL(a.href); a.remove(); }, 500);
  }
  document.addEventListener('click', function(e){
    var a = e.target.closest('[data-act]'); if (!a || !document.getElementById('gc').contains(a)) return; var act = a.getAttribute('data-act');
    if (act === 'skip') { halt(); hush(); next(); }
    if (act === 'toout') toOut();
    if (act === 'again') { userPath = false; setVals('gc-sl-in', [5, 5, 5]); recommend(); show('in'); }
    if (act === 'ics') ics();
    if (act === 'reset' && confirm(txt(S.reset_q))) { save({s: [], k: {}, rem: 0}); hist(); stones(false); week(); segSet('gc-rem', '0'); remSet(0); }
  });

  // ---------- taşlar ve kartlar
  var cards = $('gc-cards'); cards.classList.add('js');
  function stones(fresh){
    var d = load(), n = Math.min(14, days(d).length);
    $('gc-done-n').textContent = n;
    document.querySelectorAll('#gc-bigbag .st, header .gc-bag .st').forEach(function(s){ s.classList.toggle('gone', +s.getAttribute('data-i') <= n); });
    cards.querySelectorAll('article').forEach(function(a){ var k = +a.getAttribute('data-n'); a.classList.toggle('lk', k > n); a.classList.toggle('new', !!fresh && k === n); });
  }
  $('gc-all').addEventListener('click', function(){ var on = cards.classList.toggle('all'); this.textContent = txt(on ? S.all_hide : S.all_show); });
  stones(false);

  // ---------- gün içi kontrol
  var tog = $('gc-tog');
  tog.addEventListener('click', function(e){ var b = e.target.closest('button'); if (b) b.setAttribute('aria-pressed', String(b.getAttribute('aria-pressed') !== 'true')); });
  function week(){
    var d = load(), w = $('gc-week'), l = $('gc-wl'), wd = txt(S.wd).split(','), now = new Date(), vals7 = [], labs = [];
    for (var i = 6; i >= 0; i--) { var t = new Date(now.getFullYear(), now.getMonth(), now.getDate() - i); vals7.push(d.k[day(t.getTime())] || 0); labs.push(wd[(t.getDay() + 6) % 7]); }
    var mx = Math.max(4, Math.max.apply(null, vals7));
    w.innerHTML = vals7.map(function(v, i){ return '<i' + (i === 6 ? ' class="t"' : '') + ' style="height:' + Math.max(4, Math.round(v / mx * 84)) + 'px"></i>'; }).join('');
    l.innerHTML = labs.map(function(x){ return '<span>' + x + '</span>'; }).join('');
    $('gc-today-n').textContent = vals7[6];
  }
  $('gc-chk-go').addEventListener('click', function(){
    var d = load(), k = day(); d.k[k] = (d.k[k] || 0) + 1; save(d); week();
    tog.querySelectorAll('button').forEach(function(b){ b.setAttribute('aria-pressed', 'false'); });
    beep(660, .18, .05); hideBan();
  });
  var remT = null, remNext = 0, baseTitle = document.title;
  function remSet(m){
    clearInterval(remT); remT = null; remNext = 0;
    var d = load(); d.rem = m; save(d);
    if (m > 0) { remNext = Date.now() + m * 6e4 / X; remT = setInterval(function(){ if (Date.now() >= remNext) { remNext = Date.now() + m * 6e4 / X; fire(); } }, 1000); }
  }
  function fire(){
    $('gc-ban-t').innerHTML = S.ban; $('gc-ban').hidden = false; document.title = '• ' + baseTitle;
    beep(587, .25, .06); try { if (navigator.vibrate) navigator.vibrate([120, 80, 120]); } catch (e) {}
  }
  function hideBan(){ $('gc-ban').hidden = true; document.title = baseTitle; }
  $('gc-ban-ok').addEventListener('click', function(){ hideBan(); var c = $('kontrol'); if (c) c.scrollIntoView({behavior: 'smooth', block: 'start'}); });
  segBind('gc-rem', function(v){ remSet(+v); });
  (function(){ var d = load(); if ([45, 60, 90].indexOf(d.rem) >= 0) { segSet('gc-rem', String(d.rem)); remSet(d.rem); } })();
  week(); hist();

  window.__gc = {x: X, cur: function(){ return cur; }, step: function(){ return plan[pi] ? plan[pi][0] : null; }, plan: function(){ return plan.map(function(p){ return p[0]; }); },
    fire: fire, data: load, toOut: toOut};
})();
</script>
'''

page("gorunmez-canta.html", "Görünmez Çanta: Boyun, Bel ve Stres",
     "Stres boyna ve bele nasıl yük bindirir? Gerginliğinizin haritasını çıkarın, boyun ya da bel için 6 dakikalık sesli seansı yapın, her gün bir taş bırakıp yeni bir bilim kartı açın. Gün içi çanta kontrolü ve kanıt pusulasıyla.",
     "gorunmez-canta.html", GC_CSS, GC_BODY, GC_JS,
     seo_title="Görünmez Çanta: Boyun, Bel ve Stres için 6 Dakikalık Seans | İhsan Eren", faq_items=GC_FAQ)
