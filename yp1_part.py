# -*- coding: utf-8 -*-
# Yürüyüş fazları (yuruyus-fazlari.html / en/gait-phases.html). Canlandırma: rig_part.py. Betikte görünür metin yok.
GF = [ # ad, yüzde, ne olur, kaslar, klinikte neye bakarız
 (T("İlk temas", "Initial contact"), "%0–2", 1, T("Topuk yere değer. Kalça bükülü, diz neredeyse düz, ayak bileği yaklaşık dik açıdadır.", "The heel touches the ground. The hip is bent, the knee is almost straight and the ankle is at about a right angle."),
  T("Kalçayı geriye çeken kaslar, dizi büken kaslar ve ayak ucunu yukarıda tutan kaslar", "The muscles that pull the hip back, the ones that bend the knee and the ones that hold the toes up"),
  T("Önce topuk mu değiyor, yoksa ayak düz mü ya da ucuyla mı iniyor?", "Does the heel land first, or does the foot come down flat or toes first?"), .01),
 (T("Yüklenme", "Loading response"), "%2–12", 7, T("Vücut ağırlığı öndeki bacağa geçer, taban yere iner. Diz yaklaşık 15 derece bükülür; ilk darbe burada yumuşatılır.", "Body weight moves onto the front leg and the sole comes down. The knee bends about 15 degrees, which softens the first impact."),
  T("Uyluğun ön kası ve kalçanın yan kasları", "The front of the thigh and the side of the hip"),
  T("Diz yumuşakça bükülüyor mu, kilitli mi kalıyor, yoksa boşalıyor mu?", "Does the knee bend gently, stay locked or give way?"), .07),
 (T("Orta duruş", "Midstance"), "%12–31", 21, T("Tek ayak üstündesiniz. Öbür ayak yanından geçerken gövde, yerdeki sabit ayağın üzerinden öne ilerler.", "You are on one leg. As the other foot passes by, your body moves forward over the foot that is fixed on the ground."),
  T("Baldır kasları; bacağın öne kayışını frenler", "The calf muscles, which act as a brake on the leg as it moves forward"),
  T("Leğen kemiği yana düşüyor mu, gövde duran bacağa doğru eğiliyor mu?", "Does the pelvis drop to one side, or does the trunk lean over the standing leg?"), .22),
 (T("Son duruş", "Terminal stance"), "%31–50", 40, T("Topuk yerden kalkar, ağırlık ayağın ön kısmına kayar. Bacak gövdenin gerisinde kalır; ileri gitme gücü burada hazırlanır.", "The heel lifts and weight moves to the front of the foot. The leg is now behind the body, and the push forward is prepared here."),
  T("Baldır kasları bu evrede hızlandırıcıdır", "In this phase the calf muscles act as the accelerator"),
  T("Topuk zamanında kalkıyor mu, kalça geriye açılabiliyor mu?", "Does the heel lift on time, and can the hip open backwards?"), .42),
 (T("Salınıma hazırlık", "Pre-swing"), "%50–62", 56, T("Öbür ayak yere değmiştir; iki ayak kısa süre birlikte yerdedir. Yük karşıya geçerken diz hızla bükülür ve parmak ucu yerden ayrılmaya hazırlanır.", "The other foot has landed, so both feet share the ground for a moment. As the load moves across, the knee bends quickly and the toes get ready to leave the ground."),
  T("Kalçayı büken kaslar devreye girer", "The muscles that bend the hip switch on"),
  T("Yük öbür bacağa rahatça geçiyor mu, yoksa adım aceleyle mi kısalıyor?", "Does the load move across smoothly, or is the step cut short in a hurry?"), .56),
 (T("İlk salınım", "Initial swing"), "%62–75", 68, T("Ayak yerden ayrılır. Bacağı kısaltıp öne taşımak için kalça ve diz birlikte bükülür.", "The foot leaves the ground. The hip and knee bend together to shorten the leg and carry it forward."),
  T("Kalçayı büken kaslar ve ayak ucunu kaldıran kaslar", "The muscles that bend the hip and the ones that lift the toes"),
  T("Ayak ucu sürtüyor mu, bacak yandan dolaştırılıyor mu?", "Do the toes drag, or does the leg swing around in an arc?"), .68),
 (T("Orta salınım", "Mid-swing"), "%75–87", 81, T("Salınan ayak, yerdeki ayağın yanından geçer. Parmak ucunun yere takılmaması gereken an burasıdır.", "The swinging foot passes the foot on the ground. This is the moment when the toes must not catch."),
  T("Ayak ucunu kaldıran kaslar çalışmayı sürdürür", "The muscles that lift the toes keep working"),
  T("Ayak ucu yeterince yükseliyor mu?", "Do the toes lift high enough?"), .81),
 (T("Son salınım", "Terminal swing"), "%87–100", 94, T("Diz açılır, bacak yavaşlar ve topuk yeni adıma hazırlanır. Çevrim başa döner.", "The knee straightens, the leg slows down and the heel gets ready for the next step. The cycle starts again."),
  T("Kalçayı geriye çeken kaslar, dizi büken ve açan kaslar ile ayak ucunu kaldıran kaslar birlikte fren yapar", "The hip extensors, the muscles on both sides of the knee and the toe lifters brake together"),
  T("Diz açılabiliyor mu, iki tarafın adım boyu eşit mi?", "Can the knee straighten, and are the steps the same length on both sides?"), .94),
]
GF_CSS = NECK_CSS + YP_CSS + """
  .gf-rail{position:relative;height:10px;margin:16px 16px 0;display:flex;gap:2px}
  .gf-rail i{display:block;height:10px;background:rgba(216,178,94,.42);border-radius:3px}
  .gf-rail i.sw{background:rgba(143,164,118,.42)}
  .gf-rail i.on{background:var(--gold)}
  .gf-rail b{position:absolute;top:-5px;width:4px;height:20px;margin-left:-2px;border-radius:3px;background:var(--ink);box-shadow:0 0 12px rgba(236,229,207,.7)}
  .gf-key{display:flex;justify-content:space-between;margin:6px 16px 0;font-size:12.5px;color:var(--muted)}
  .lab .gf-ph{display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:6px;padding:12px 14px 2px}
  .lab .gf-ph button{border-radius:12px;padding:9px 6px;font-size:13px}
  .gf-ph small{display:block;font-size:11.5px;opacity:.75;margin-top:2px;font-weight:400}
  @media (max-width:900px){.lab .gf-ph{grid-template-columns:repeat(4,minmax(0,1fr))}}
  @media (max-width:420px){.lab .gf-ph button{font-size:12.5px;padding:9px 3px}}
  #gfp{margin-top:14px;min-height:150px}
"""
_tog = lambda k, t, on=True: f'<button type="button" data-t="{k}" aria-pressed="{"true" if on else "false"}">{t}</button>'
GF_LAB = ('<div class="lab" id="gf"><canvas role="img" aria-label="' + T("Yürüyen insan figürü: kemikler, çalışan kaslar ve ağırlık merkezi", "Walking human figure showing the bones, the working muscles and the centre of mass") + '"></canvas>'
 '<div class="gf-rail" aria-hidden="true">' + "".join(f'<i style="flex:{w}"{" class=sw" if i > 4 else ""}></i>' for i, w in enumerate((2, 10, 19, 19, 12, 13, 12, 13))) + '<b></b></div>'
 '<div class="gf-key" aria-hidden="true"><span>' + T("Ayak yerde: çevrimin yaklaşık %60'ı", "Foot on the ground: about 60% of the cycle") + '</span><span>' + T("Havada: %40", "In the air: 40%") + '</span></div>'
 '<div class="gf-ph" role="group" aria-label="' + T("Fazlar", "Phases") + '">' + "".join(f'<button type="button" data-p="{i}" data-at="{g[6]}" aria-pressed="{"true" if i == 0 else "false"}">{g[0]}<small>{g[1]}</small></button>' for i, g in enumerate(GF)) + '</div>'
 '<div class="lab-bar"><button type="button" data-play aria-pressed="false"><span data-a>' + T("Durdur", "Pause") + '</span><span data-b hidden>' + T("Yürüt", "Walk") + '</span></button><button type="button" data-slow aria-pressed="true">' + T("Ağır çekim", "Slow motion") + '</button><span class="sp"></span>'
 + _tog("bone", T("Kemikler", "Bones")) + _tog("mus", T("Kaslar", "Muscles")) + _tog("trail", T("Hareket izi", "Motion trail")) + _tog("com", T("Ağırlık merkezi", "Centre of mass")) + '</div></div>')
GF_PAN = '<div id="gfp" aria-live="polite">' + "".join(
 f'<div class="pan" data-n="{i}"{"" if i == 0 else " hidden"}><p class="pk">{i + 1} / 8 · {g[1]}</p><h3>{g[0]}</h3><dl><div><dt>{T("Ne olur?", "What happens?")}</dt><dd>{g[3]}</dd></div><div><dt>{T("Çalışan kaslar", "Working muscles")}</dt><dd>{g[4]}</dd></div><div><dt>{T("Klinikte neye bakarız?", "What do we look for?")}</dt><dd>{g[5]}</dd></div></dl></div>' for i, g in enumerate(GF)) + '</div>'
GF_FAQ = [
 (T("Fazların hepsini bilmem gerekiyor mu?", "Do I need to know all the phases?"), T("Hayır. Bu bilgi fizyoterapistin işidir. Sizin için önemli olan tek şey, yürüyüşünüzde yeni ya da artan bir değişikliği fark edip anlatabilmeniz: “Ayağım takılıyor”, “dizim boşalıyor”, “bir adımım kısa kalıyor” gibi.", "No. That is the physiotherapist's job. What matters for you is noticing a new or growing change in your walk and being able to describe it: “my foot catches”, “my knee gives way”, “one step is shorter”.")),
 (T("Topuğa mı, ayak ucuna mı basmalıyım?", "Should I land on my heel or my toes?"), T("Olağan yürüyüşte yere önce topuk değer. Koşmak farklıdır; bu sayfa yalnızca yürüyüşü anlatır. Topuğunuzu bilerek sert vurmanıza gerek yok, rahat adım atmanız yeterlidir.", "In ordinary walking the heel touches first. Running is different; this page covers walking only. You do not need to strike hard with your heel. A comfortable step is enough.")),
 (T("Ağırlık merkezi nerede?", "Where is the centre of mass?"), T("Ayakta dururken leğen bölgesinde, sağrı kemiğinin (sakrum) ikinci omurunun yaklaşık 5 cm önündedir. Yürürken yukarı aşağı ve sağa sola yumuşak dalgalar çizer. Şekildeki altın nokta bunu gösterir.", "When you stand it is in the pelvis, about 5 cm in front of the second vertebra of the sacrum (S2). As you walk it traces smooth waves up and down and side to side. The gold dot in the picture shows this.")),
 (T("Adımlarım eşit değil, bu kötü mü?", "My steps are uneven. Is that bad?"), T("Küçük farklar olağandır. Yeni başlayan, artan ya da ağrı, güçsüzlük veya düşmeyle birlikte olan eşitsizlik değerlendirilmelidir. Aniden başladıysa, özellikle yüzde kayma, kolda ya da bacakta güçsüzlük veya konuşma bozukluğu varsa 112'yi arayın.", "Small differences are normal. Unevenness that is new, growing, or comes with pain, weakness or falls should be assessed. If it started suddenly, especially with a drooping face, weakness in an arm or leg, or slurred speech, call 112.")),
]
GF_SRC = [S_KIM, "Thompson DM. " + ext("https://ouhsc.edu/bserdac/dthompso/web/gait/terms.htm", "Conventions for naming parts of the gait cycle") + ". University of Oklahoma Health Sciences Center.",
 "University of Missouri, PM&amp;R. " + ext("https://medicine.missouri.edu/sites/default/files/pm-r/Normal_Gait.pdf", "Normal gait") + "."]
GF_BODY = yp_head(T("Yürüyüş", "Walking"), T("Bir adımın içinde sekiz sahne", "Eight scenes inside a single step"),
 T("Yürümeyi düşünmeden yaparız; oysa her adımda kaslar, eklemler ve denge saniyeden kısa sürede sırayla devreye girer. Fizyoterapistler bu akışı sekiz faza ayırır. Aşağıdaki figürü yürütün, istediğiniz anda durdurun ve içine bakın.", "We walk without thinking, yet in every step the muscles, joints and balance take turns in less than a second. Physiotherapists divide this flow into eight phases. Make the figure below walk, stop it at any moment and look inside.")) + f'''
<main>
  {sec(GF_LAB + GF_PAN + '<p class="lab-n">' + T("Şematik modeldir: eklem açıları ve kas zamanlaması olağan yürüyüşe yaklaşık olarak çizilmiştir, sizin yürüyüşünüzün ölçümü değildir.", "This is a schematic model: joint angles and muscle timing are drawn close to typical walking. It is not a measurement of your own walk.") + '</p>', "laboratuvar")}
  {yp_stats([("%60", T("Bir ayağın yerde kaldığı süre", "Time each foot spends on the ground")), ("%40", T("Aynı ayağın havada olduğu süre", "Time the same foot spends in the air")), ("%20", T("İki ayağın birlikte yerde olduğu süre", "Time both feet share the ground")), ("5 cm", T("Ağırlık merkezinin sağrı kemiğinin (sakrum) önündeki yaklaşık uzaklığı", "Approximate distance of the centre of mass in front of the sacrum"))])}
  {sec('<div><p class="big">' + T("Yürümek, arka arkaya tek ayak üstünde durmaktır.", "Walking is standing on one leg, over and over again.") + '</p></div><div><p class="soft">' + T("İki ayak çevrimin yalnızca yaklaşık %20'sinde birlikte yerdedir. Geri kalan yaklaşık %80'de bütün ağırlığınızı tek bacak taşır. Bu yüzden iyi bir yürüyüş yalnızca bacak gücü değil, denge işidir.", "Both feet are on the ground together for only about 20% of the cycle. For the other 80% or so, one leg carries all your weight. So walking well is not only about leg strength; it is about balance.") + '</p><p class="soft">' + T('Kendinizi denemek isterseniz <a href="denge-testi.html">10 saniye denge testine</a>, hızınızı ölçmek isterseniz <a href="yurume-hizi-testi.html">yürüme hızı testine</a> bakabilirsiniz.', 'To try it yourself, see the <a href="denge-testi.html">10-second balance test</a>. To measure your pace, see the <a href="yurume-hizi-testi.html">walking speed test</a>.') + '</p></div>', "", "wrap two")}
  {sec(h2(T("Üç görev, sekiz faz", "Three jobs, eight phases"), T("Sekiz fazı ezberlemek yerine üç göreve bölmek işi kolaylaştırır.", "Instead of memorising eight phases, it helps to split them into three jobs.")) + cards([
   (T("Faz 1–2", "Phases 1–2"), T("Ağırlığı karşıla", "Accept the weight"), T("Bacak yere iner ve vücudu yumuşakça üstüne alır. Ayak ucunu kaldıran kaslar ve uyluğun ön kası burada belirleyicidir.", "The leg lands and takes the body on gently. The toe lifters and the front of the thigh matter most here.")),
   (T("Faz 3–4", "Phases 3–4"), T("Tek bacakta taşı", "Carry it on one leg"), T("Gövde duran ayağın üzerinden geçer. Kalçanın yan kasları leğeni düz tutar, baldır hem fren hem motor olur.", "The body passes over the standing foot. The side hip muscles keep the pelvis level, while the calf is both brake and engine.")),
   (T("Faz 5–8", "Phases 5–8"), T("Bacağı öne taşı", "Bring the leg forward"), T("Yük karşıya geçer, diz bükülür, ayak yere takılmadan ilerler ve topuk yeni adıma hazırlanır.", "The load moves across, the knee bends, the foot travels without catching and the heel gets ready for the next step."))]), "gorevler")}
  {sec(h2(T("Hangi belirti hangi rehbere götürür?", "Which sign leads to which guide?")) + dots([
   T('Ayak ucu sürtüyor ya da takılıyorsa: <a href="dusuk-ayak.html">düşük ayak</a>', 'Toes drag or catch: <a href="dusuk-ayak.html">foot drop</a>'),
   T('Yürüdükçe baldır ağrıyor, durunca geçiyorsa: <a href="periferik-arter-hastaligi.html">bacak damar tıkanıklığı</a>', 'Calf pain that comes with walking and eases when you stop: <a href="periferik-arter-hastaligi.html">peripheral artery disease</a>'),
   T('Yürürken bacaklar ağrıyor, öne eğilince rahatlıyorsa: <a href="dar-kanal.html">dar kanal</a>', 'Leg pain when walking that eases when you lean forward: <a href="dar-kanal.html">lumbar spinal stenosis</a>'),
   T('Adımlar küçülüyor, ayaklar yere yapışıyor gibiyse: <a href="parkinson.html">Parkinson hastalığında egzersiz</a>', 'Steps get small or feet feel glued to the floor: <a href="parkinson.html">exercise in Parkinson’s disease</a>'),
   T('Ellerde beceriksizlik ve bacaklarda sertlik birlikteyse: <a href="boyunda-omurilik-basisi.html">boyunda omurilik basısı</a>', 'Clumsy hands together with stiff legs: <a href="boyunda-omurilik-basisi.html">spinal cord compression in the neck</a>')]) + '<p class="soft">' + T("Bu eşleşmeler tanı koymaz; aynı belirtinin başka nedenleri de olabilir. Neden için muayene gerekir.", "These matches are not a diagnosis; the same sign can have other causes. Finding the cause takes an examination.") + '</p>', "belirtiler")}
  {yp_end(GF_FAQ, (T("Yürüyüş değerlendirmesi ve yürüme eğitimi", "Gait assessment and walking training"), "yürüyüş değerlendirmesi"), GF_SRC)}
</main>'''
GF_JS = yp_js(r"""
  var box = document.getElementById('gf'), cv = box.querySelector('canvas'), t = .02, run = !G.still, slow = true, on = {bone: 1, mus: 1, trail: 1, com: 1}, cur = -1;
  var E = [.02, .12, .31, .5, .62, .75, .87, 1], P = G.P(), rail = box.querySelectorAll('.gf-rail i'), mk = box.querySelector('.gf-rail b'), bt = box.querySelectorAll('[data-p]'), pn = document.querySelectorAll('#gfp [data-n]');
  function phase(x){ var i = 0; while (x >= E[i]) i++; return i; }
  function show(i){ if (i === cur) return; cur = i; bt.forEach(function(b, n){ b.setAttribute('aria-pressed', n === i); }); rail.forEach(function(r, n){ r.classList.toggle('on', n === i); }); pn.forEach(function(p, n){ p.hidden = n !== i; }); }
  function draw(dt){
    if (run) t += dt * (slow ? .22 : .8);
    var f = G.fit(cv), c = f.c, w = f.w, h = f.h, gy = h - 38, K = Math.min((h - 62) / 1.06, w * .82), cx = w * (w < 640 ? .52 : .56), cam = P.S * t, u = ((t % 1) + 1) % 1, i, n;
    c.clearRect(0, 0, w, h);
    function V(x0){ return function(q){ return [cx + (x0 - cam + q[0]) * K, gy - q[1] * K]; }; }
    // zemin
    var g = c.createLinearGradient(0, 0, w, 0); g.addColorStop(0, 'rgba(236,229,207,0)'); g.addColorStop(.5, 'rgba(236,229,207,.45)'); g.addColorStop(1, 'rgba(236,229,207,0)'); c.fillStyle = g; c.fillRect(0, gy, w, 1.5);
    for (i = Math.floor((cam - 2) * 10); i < (cam + 2) * 10; i++) { var gx = cx + (i / 10 - cam) * K, ga = Math.max(0, 1 - Math.abs(gx - cx) / (w * .55)); c.fillStyle = 'rgba(236,229,207,' + (.22 * ga) + ')'; c.fillRect(gx, gy + 5, 1, i % 5 ? 5 : 10); }
    if (on.trail) { // hareket izi: geçmiş anların altın iskeleti
      var N = 18, back = Math.ceil(cx / K / P.S * N) + 2, first = Math.floor(t * N);
      for (n = back; n >= 0; n--) { var tt = (first - n) / N, age = t - tt, a = Math.max(0, .5 * Math.exp(-age * 1.15) * Math.min(1, age * 14)); if (a < .015) continue; var o = G.pose(tt, P), v = V(P.S * tt), l = o.near, q = G.parts(l.a); c.globalAlpha = a; var col = '#e2ab47'; G.line(c, v, l.h, l.k, 1.3, col); G.line(c, v, l.k, [l.a.x, l.a.z], 1.3, col); G.line(c, v, [l.a.x, l.a.z], q.tip, 1.1, col); G.line(c, v, l.h, o.sh, 1, '#c9c6ad'); G.line(c, v, o.sh, o.sp.hc, 1, '#c9c6ad'); G.line(c, v, o.sh, o.an.e, .8, '#c9c6ad'); G.line(c, v, o.an.e, o.an.w, .8, '#c9c6ad'); G.dot(c, v, l.k, 2, col); G.dot(c, v, [l.a.x, l.a.z], 1.8, col); G.dot(c, v, l.h, 2, col); }
      c.globalAlpha = 1;
    }
    var o = G.pose(t, P), v = V(cam);
    // basınç: yerdeki ayağın altında topuktan parmağa akan ışık
    [o.far, o.near].forEach(function(l, j){ if (!l.a.on) return; var s = j ? u : (u + .5) % 1, k = s / .62, q = G.parts(l.a), px = G.mix(q.heel[0], q.tip[0], G.smooth(k * 1.05)), p = v([px, 0]), r = K * .1, A = (j ? .75 : .3) * Math.min(1, k * 8, (1 - k) * 6), gr = c.createRadialGradient(p[0], p[1], 0, p[0], p[1], r); gr.addColorStop(0, 'rgba(240,160,60,' + A + ')'); gr.addColorStop(1, 'rgba(240,160,60,0)'); c.save(); c.translate(p[0], p[1]); c.scale(1, .32); c.translate(-p[0], -p[1]); c.fillStyle = gr; c.beginPath(); c.arc(p[0], p[1], r, 0, 7); c.fill(); c.restore(); });
    c.save(); c.shadowColor = 'rgba(226,171,71,.35)'; c.shadowBlur = 26; G.body(c, v, o, {near: '#8fa476', far: '#4d5f45', arm: '#a6b98d'}); c.restore();
    if (on.bone) G.bones(c, v, o, K, 'rgba(240,234,214,.92)');
    if (on.mus) G.muscles(c, v, o, K, u);
    if (on.com) { c.strokeStyle = 'rgba(226,171,71,.85)'; c.lineWidth = 2; c.setLineDash([2, 6]); c.lineCap = 'round'; c.beginPath(); for (n = 60; n >= 0; n--) { var T0 = t - n / 40, po = G.pose(T0, P), p = V(P.S * T0)(po.com); if (n === 60) c.moveTo(p[0], p[1]); else c.lineTo(p[0], p[1]); } c.stroke(); c.setLineDash([]); G.dot(c, v, o.com, 11, 'rgba(226,171,71,.25)'); G.dot(c, v, o.com, 5.5, '#f3c566'); }
    mk.style.left = (u * 100) + '%'; show(phase(u));
  }
  function play(r){ run = r; var b = box.querySelector('[data-play]'); b.querySelector('[data-a]').hidden = !r; b.querySelector('[data-b]').hidden = r; }
  box.addEventListener('click', function(e){
    var b = e.target.closest('button'); if (!b) return;
    if (b.hasAttribute('data-p')) { play(false); t = Math.floor(t) + parseFloat(b.getAttribute('data-at')); draw(0); }
    else if (b.hasAttribute('data-play')) play(!run);
    else if (b.hasAttribute('data-slow')) { slow = !slow; b.setAttribute('aria-pressed', slow); }
    else { var k = b.getAttribute('data-t'); on[k] = !on[k]; b.setAttribute('aria-pressed', !!on[k]); draw(0); }
  });
  play(run); G.loop(cv, draw);
""")
page("yuruyus-fazlari.html", T("Yürüyüşün Fazları", "The Phases of Walking"),
     T("Bir adımın sekiz fazını canlandırmayla görün: topuk ne zaman basar, hangi kas ne zaman çalışır, ağırlık merkezi nasıl ilerler ve klinikte neye bakılır.", "See the eight phases of a step in motion: when the heel lands, which muscle works when, how the centre of mass travels and what clinicians look for."),
     "yuruyus-fazlari.html", GF_CSS, GF_BODY, GF_JS, seo_title=T("Yürüyüşün 8 Fazı: Canlandırmalı Anlatım | İhsan Eren", "The 8 Phases of Walking, Animated | İhsan Eren"),
     about={"@type": "Thing", "name": T("Yürüyüş analizi ve yürüyüş fazları", "Gait and its phases")}, faq_items=GF_FAQ)
