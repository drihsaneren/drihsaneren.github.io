// 1. Yürüyüş · 100 vuruş/dk = dakikada 100 adım; her vuruş bir adım
var BT = .6, DUR = 57.6, EV = [], PN = G.P({S: .78});
function strike(c, t, cx, gy, K, a){ // adım halkaları
  var n = Math.floor(t / BT); for (var i = 0; i < 4; i++) { var s = (n - i) * BT, ag = t - s; if (ag < 0 || ag > 1.5) continue; var near = ((n - i) % 2 + 2) % 2 === 0, x = cx + (G.foot(0, PN).x - PN.S * ag / 1.2 - .02) * K, k = eo(ag / 1.1); c.save(); c.translate(x, gy); c.scale(1, .26); for (var j = 0; j < 2; j++) { var kk = eo((ag - j * .12) / 1.1); if (kk <= 0) continue; c.strokeStyle = 'rgba(243,197,102,' + (1 - kk) * .9 * a * (near ? 1 : .6) + ')'; c.lineWidth = K * .008 * (1 - kk) + 1.5; c.beginPath(); c.arc(0, 0, K * (.02 + .2 * kk), 0, 7); c.stroke(); } gl(c, 0, 0, K * .17, '243,180,80', .75 * (1 - k) * a); c.restore(); }
}
function walk(c, ph, o){ // cx, gy, K, trail, com, mus, bones
  var P = o.P || PN, K = o.K, cx = o.cx, gy = o.gy, cam = P.S * ph, u = fr(ph), n, L = K / 420; function V(x0){ return function(q){ return [cx + (x0 - cam + q[0]) * K, gy - q[1] * K]; }; }
  if (o.trail) { var N = 18, back = o.back || 26, first = Math.floor(ph * N); for (n = back; n >= 0; n--) { var tt = (first - n) / N, age = ph - tt, a = Math.max(0, .62 * Math.exp(-age * 1.2) * Math.min(1, age * 14)) * o.trail; if (a < .015) continue; var o2 = G.pose(tt, P), v2 = V(P.S * tt), l = o2.near, q = G.parts(l.a), g1 = '#e2ab47', g2 = '#c9c6ad'; c.globalAlpha = a; G.line(c, v2, l.h, l.k, 1.6 * L, g1); G.line(c, v2, l.k, [l.a.x, l.a.z], 1.6 * L, g1); G.line(c, v2, [l.a.x, l.a.z], q.tip, 1.4 * L, g1); G.line(c, v2, l.h, o2.sh, 1.2 * L, g2); G.line(c, v2, o2.sh, o2.sp.hc, 1.2 * L, g2); G.line(c, v2, o2.sh, o2.an.e, L, g2); G.line(c, v2, o2.an.e, o2.an.w, L, g2); G.dot(c, v2, l.k, 2.4 * L, g1); G.dot(c, v2, [l.a.x, l.a.z], 2 * L, g1); } c.globalAlpha = 1; }
  var p = G.pose(ph, P), v = V(cam);
  c.save(); c.shadowColor = 'rgba(226,171,71,.4)'; c.shadowBlur = 40; G.body(c, v, p, {near: '#8fa476', far: '#4d5f45', arm: '#a6b98d'}); c.restore();
  if (o.bones !== 0) G.bones(c, v, p, K, 'rgba(240,234,214,.92)'); if (o.mus !== 0) G.muscles(c, v, p, K, u);
  if (o.com) { c.strokeStyle = 'rgba(243,197,102,' + .9 * o.com + ')'; c.lineWidth = 2.4 * L; c.setLineDash([2 * L, 7 * L]); c.lineCap = 'round'; c.beginPath(); for (n = 50; n >= 0; n--) { var T0 = ph - n / 40, z = V(P.S * T0)(G.pose(T0, P).com); c[n === 50 ? 'moveTo' : 'lineTo'](z[0], z[1]); } c.stroke(); c.setLineDash([]); G.dot(c, v, p.com, 12 * L, 'rgba(226,171,71,' + .3 * o.com + ')'); G.dot(c, v, p.com, 5.5 * L, '#f3c566'); }
  return {o: p, v: v};
}
function floor(c, gy, a){ var g = c.createLinearGradient(0, 0, W, 0); g.addColorStop(0, 'rgba(236,229,207,0)'); g.addColorStop(.5, 'rgba(236,229,207,' + .5 * a + ')'); g.addColorStop(1, 'rgba(236,229,207,0)'); c.fillStyle = g; c.fillRect(0, gy, W, 3); }
var RF = mk(W, H);
function mirror(c, gy, a, fn){ var k = RF.getContext('2d'); k.setTransform(1, 0, 0, 1, 0, 0); k.clearRect(0, 0, W, H); fn(k); c.save(); c.globalAlpha = a; c.translate(0, gy * 2); c.scale(1, -1); c.drawImage(RF, 0, 0); c.restore(); var g = c.createLinearGradient(0, gy, 0, gy + 330); g.addColorStop(0, 'rgba(24,35,22,.15)'); g.addColorStop(1, 'rgba(24,35,22,1)'); c.fillStyle = g; c.fillRect(0, gy + 3, W, 900); c.drawImage(RF, 0, 0); }

// 1 · soru
function s1(c, u){
  var z = ss(u, 2.5, 4.5), K = mx(2450, 1010, z), gy = mx(1130, 1300, z), ph = u / 1.2;
  gl(c, 540, gy, 620, '226,171,71', .16); mirror(c, gy, .22, function(k){ walk(k, ph, {K: K, cx: 540, gy: gy, bones: 1, mus: 1}); }); floor(c, gy, 1); strike(c, u, 540, gy, K, 1);
  c.save(); c.globalAlpha = ss(u, 2.6, 3.4); topfade(c, 300, 720); c.restore(); c.save(); c.globalAlpha = 1 - z; fade(c, 1250, 1400, 0); c.restore();
  wr(c, 'Bugün kaç kez\ntek ayak üstünde\ndurdunuz?', 540, 1370, 82, u - .15, {out: 2.55, st: .14, lh: 1.12});
  wr(c, 'Her adımda *bir* *kez.*', 540, 400, 98, u - 3, {st: .1});
}
// 2 · sekiz faz
var PH = [['İlk temas', 'Topuk yere değer.'], ['Yüklenme', 'Diz bükülür, darbeyi yumuşatır.'], ['Orta duruş', 'Bütün ağırlık tek bacakta.'], ['Son duruş', 'Topuk kalkar, itiş hazırlanır.'], ['Salınıma hazırlık', 'Yük öbür ayağa geçer.'], ['İlk salınım', 'Ayak yerden ayrılır.'], ['Orta salınım', 'Parmak ucu takılmadan geçer.'], ['Son salınım', 'Diz açılır, yeni adım başlar.']];
var ED = [0, .02, .12, .31, .5, .62, .75, .87, 1], MD = [.008, .07, .215, .41, .56, .685, .81, .94];
function dial(c, x, y, r, u, act, k, all){ for (var i = 0; i < 8; i++) { var a0 = -Math.PI / 2 + (Math.max(ED[i], i ? 0 : 0) + (i ? .006 : 0)) * 6.283, a1 = -Math.PI / 2 + (ED[i + 1] - .006) * 6.283; if (i === 0) { a0 = -Math.PI / 2 - .02; a1 = -Math.PI / 2 + .1; } if (i === 1) a0 += .02; var on = i === act, dn = i < act; c.strokeStyle = on ? '#f3c566' : dn && !all ? 'rgba(226,171,71,.45)' : 'rgba(236,229,207,.16)'; c.lineWidth = on ? 20 : 10; c.lineCap = 'round'; if (on) { c.save(); c.shadowColor = 'rgba(243,197,102,.9)'; c.shadowBlur = 34; } c.beginPath(); c.arc(x, y, r, a0, Math.max(a0 + .01, a1 - (i < 5 ? .012 : .01))); c.stroke(); if (on) c.restore(); }
  var an = -Math.PI / 2 + u * 6.283; c.fillStyle = '#fff3d2'; c.beginPath(); c.arc(x + Math.cos(an) * r, y + Math.sin(an) * r, 15, 0, 7); c.fill(); c.strokeStyle = 'rgba(243,197,102,.35)'; c.lineWidth = 2; c.beginPath(); c.moveTo(x + Math.cos(an) * (r - 46), y + Math.sin(an) * (r - 46)); c.lineTo(x + Math.cos(an) * (r - 24), y + Math.sin(an) * (r - 24)); c.stroke(); }
function s2(c, u){
  var i = cl(Math.floor((u + .02) / 1.2), 0, 7), v = u - i * 1.2, p0 = i ? MD[i - 1] + .03 : -.07, ph = mx(p0, MD[i] + .004, ss(v, 0, .5)) + .026 * cl(v / 1.2, 0, 1), k = eo(u / .9);
  gl(c, 540, 890, 560, '143,164,118', .16); dial(c, 540, 890, 452 * (.9 + .1 * k), Math.max(0, ph), i, k); walk(c, ph + 3, {K: 740, cx: 560, gy: 1250, trail: k, com: 1, back: 24}); floor(c, 1250, .7);
  c.save(); c.font = font(38, 'F', 600); c.textAlign = 'center'; c.letterSpacing = '4px'; c.fillStyle = C.mut; c.fillText((i + 1) + ' / 8', 540, 300); c.restore();
  wr(c, PH[i][0], 540, 398, 92, v, {st: .05}); wr(c, PH[i][1], 540, 1452, 50, v - .12, {f: 'F', c: C.soft, st: .035});
}
// 3 · oyun: basılı tut
function s3(c, u){
  var ph = u / 2.4 + .3, q = fr(ph), i = 0; while (q >= ED[i + 1]) i++; var pu = .5 + .5 * Math.sin(u * 5.2);
  gl(c, 540, 890, 560, '143,164,118', .16); dial(c, 540, 890, 452, q, i, 1, 1); walk(c, ph + 3, {K: 740, cx: 560, gy: 1250, com: 1}); floor(c, 1250, .7);
  wr(c, 'Ekrana *basılı* *tutun*', 540, 318, 84, u, {st: .07}); wr(c, 'Hangi fazda yakaladınız?', 540, 390, 44, u - .3, {f: 'F', c: C.soft});
  rr(c, 180, 1392, 720, 112, 56); c.fillStyle = 'rgba(226,171,71,.16)'; c.fill(); c.strokeStyle = 'rgba(243,197,102,.75)'; c.lineWidth = 3; c.stroke(); c.font = font(60, 'M'); c.textAlign = 'center'; c.fillStyle = i ? C.ink : C.foil; c.fillText(PH[i][0] + (i ? '' : ' ★'), 540, 1470);
  for (var j = 0; j < 3; j++) { var k = fr(u / 1.2 + j / 3); c.strokeStyle = 'rgba(243,197,102,' + (1 - k) * .7 + ')'; c.lineWidth = 5; c.beginPath(); c.arc(846, 1080, 30 + k * 90, 0, 7); c.stroke(); } hand(c, 846, 1080, .6 + .4 * pu, eo(u / .4));
}
// 4 · içeride ne oluyor
var SY = [['heart', 'Kardiyoloji', '%', 47, '', 'daha düşük kalp-damar kaynaklı hayati risk', 'günde 7.000 adım, 2.000’e göre', 'Gözlemsel çalışma'], ['brain', 'Nöroloji', '+%', 2, '', 'hacim artışı, belleğin merkezi hipokampüste', 'haftada üç gün, bir yıl yürüyenlerde', 'Randomize çalışma'], ['lung', 'Göğüs hastalıkları', '+', 44, ' m', 'altı dakikada daha uzun yol', 'KOAH’ta egzersizli rehabilitasyonla', 'Randomize çalışmalar'], ['lymph', 'Lenf ve dolaşım', '3–', 6, ' kat', 'hızlanan lenf temizliği', 'uyluk kası çalışırken, 8 kişide', 'Küçük laboratuvar çalışması'], ['immune', 'İmmünoloji', '%', 43, '', 'daha az hastalıklı gün (üst solunum yolu)', 'haftada en az beş gün egzersizle', 'Gözlemsel çalışma'], ['gut', 'Gastroenteroloji', '', 9, ' çalışma', 'kabızlıkta daha çok düzelme', 'kanıt zayıf ama denemesi kolay', 'Randomize çalışmalar'], ['sugar', 'Endokrinoloji', '%', 12, '', 'daha düşük yemek sonrası şeker', 'her öğünden sonra 10 dakika, tek 30 dakikaya göre', 'Randomize çalışma'], ['spine', 'Ortopedi ve fizyoterapi', '~', 2, ' kat', 'daha uzun ağrısız süre', 'bel ağrısı yeni geçmiş kişilerde', 'Randomize çalışma'], ['mind', 'Ruh sağlığı', '%', 22, '', 'daha düşük depresyon belirtisi riski', 'günde 7.000 adım, 2.000’e göre', 'Gözlemsel çalışma'], ['age', 'Hepsi birden', '', 0, '', '', '', '']];
var ZF = {heart: [1.5, .77], brain: [1.95, .92], lung: [1.65, .8], lymph: [1.05, .55], immune: [1.35, .7], gut: [1.7, .66], sugar: [1.36, .69], spine: [1.06, .5], mind: [1.75, .93], age: [1, .5]}, XV = mk(W, 940);
function s4(c, u){
  var D = 2.4, i = cl(Math.floor(u / D), 0, 9), v = u - i * D, k = ss(v, 0, .55), a = SY[i], b = SY[Math.max(0, i - 1)], e = {}, z0 = ZF[b[0]], z1 = ZF[a[0]]; SY.forEach(function(s, n){ e[s[0]] = n === i ? (i ? k : 1) : n === i - 1 ? 1 - k : 0; }); if (i === 9) { ['heart', 'brain', 'lung', 'lymph', 'gut', 'sugar', 'immune'].forEach(function(q){ e[q] = Math.max(e[q], .8 * k); }); }
  var x = XV.getContext('2d'); x.clearRect(0, 0, W, 940); sub(x, 0, 0, W, 940, 2, function(F){ WHD(F, u / 1.2, e, mx(z0[0], z1[0], k), mx(z0[1], z1[1], k)); }); x.save(); x.globalCompositeOperation = 'destination-in'; var g = x.createLinearGradient(0, 0, 0, 940); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(.1, '#000'); g.addColorStop(.84, '#000'); g.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = g; x.fillRect(0, 0, W, 940); x.restore(); c.drawImage(XV, 0, 270);
  c.save(); c.font = font(36, 'F', 600); c.letterSpacing = '5px'; c.textAlign = 'center'; c.fillStyle = C.mut; c.globalAlpha = eo(u); c.fillText('YÜRÜRKEN İÇERİDE', 540, 300); c.restore();
  var pos = i ? i - 1 + eo(v / .45) : 0, y = 1176; for (var n = 0; n < 9; n++) { var dx = n - pos; if (Math.abs(dx) > 1.9) continue; var s = Math.max(0, 1 - Math.abs(dx)); pill(c, SY[n][1], 540 + dx * 470, y, 440, 78, s, {z: 37, a: (.35 + .65 * s) * (i === 9 ? 1 - k : 1)}); }
  if (i > 0 && i < 9 && v < .9) hand(c, mx(760, 330, eo(v / .4)), y + 34, 1 - ss(v, .35, .5), 1 - ss(v, .5, .8)); if (i < 8 && v > D - .3) hand(c, 760, y + 34, ss(v, D - .12, D), ss(v, D - .3, D - .08));
  if (i < 9) { var N = Math.round(a[3] * eo(v / .7)), ou = i < 9 ? 1 - ss(v, D - .16, D) : 1; c.save(); c.globalAlpha = eo(v / .3) * ou; c.font = font(170, 'M'); c.textAlign = 'center'; c.fillStyle = C.foil; c.shadowColor = 'rgba(226,171,71,.45)'; c.shadowBlur = 40; c.fillText(a[2] + N + a[4], 540, 1382); c.restore(); c.save(); c.globalAlpha = ou; wr(c, a[5], 540, 1446, 42, v - .15, {f: 'F', w: 600, m: 960, st: .03}); wr(c, a[6], 540, 1498, 35, v - .28, {f: 'F', c: C.soft, m: 980, st: .02}); tag(c, a[7], 540, 1552, eo((v - .4) / .4) * ou, 28); c.restore(); }
  else { wr(c, 'Dokuz sistem.\n*Tek* *yürüyüş.*', 540, 1330, 88, v - .15, {st: .1}); }
}
// 5 · desteği açıp kapat
function s5(c, u){
  var A = ss(u, 2.4, 2.8) * (1 - ss(u, 4.75, 4.9)), Wk = ss(u, 4.9, 5.35), Co = ss(u, 7.2, 7.8), st = Wk > .5 ? 2 : A > .5 ? 1 : 0;
  gl(c, 520, 1000, 560, '143,164,118', .15); var r; sub(c, 0, 420, W, 880, 2, function(F){ r = HWD(F, .1 + u * .36, 1 / 30, A, Wk, Co); });
  wr(c, 'Ya yürümek zorlaşırsa?', 540, 338, 78, u, {out: 7.0, st: .08}); wr(c, 'Destek, ağırlığı yeniden\n*ayakların* *üstüne* toplar.', 540, 322, 74, u - 7.3, {st: .07});
  var B = [['Baston', 2.4, A], ['Yürüteç', 4.8, Wk], ['Korse', 7.2, Co]]; B.forEach(function(b, i){ var pr = Math.max(0, 1 - Math.abs(u - b[1]) / .16); pill(c, b[0], 540 + (i - 1) * 306, 1448, 280, 92, b[2], {z: 42, p: pr}); rip(c, 540 + (i - 1) * 306, 1448, u - b[1]); });
  var hx = 540 + 200, hy = 1600; B.forEach(function(b, i){ var k = ss(u, b[1] - .7, b[1] - .15); hx = mx(hx, 540 + (i - 1) * 306, k); hy = mx(hy, 1462, k); }); var pr2 = 0; B.forEach(function(b){ pr2 = Math.max(pr2, 1 - Math.abs(u - b[1]) / .16); }); hand(c, hx, hy, Math.max(0, pr2), ss(u, 1.6, 2) * (1 - ss(u, 7.7, 8.1)));
  var T = [[.5, 2.35, 'Gövde öne düşer, adım kısalır.'], [2.6, 4.75, 'Baston: üçüncü bir temas noktası.'], [5, 7.15, 'Yürüteç: yükün bir kısmını kollar alır.'], [7.4, 9.9, 'Herkese korse gerekmez; muayene karar verir.']]; T.forEach(function(q){ if (u >= q[0] && u < q[1]) wr(c, q[2], 540, 1352, 43, u - q[0], {f: 'F', c: C.soft, st: .03, out: q[1] - q[0] - .3}); });
}
// 6 · kapanış
function s6(c, u){
  var gy = 1090, ph = u / 1.2; mirror(c, gy, .2, function(k){ walk(k, ph, {K: 640, cx: 540, gy: gy, trail: 1, com: 1, back: 22}); }); floor(c, gy, 1); strike(c, u, 540, gy, 640, 1);
  wr(c, 'Duyduğunuz ritim dakikada\n*100* *adım:* orta tempo.', 540, 318, 66, u - .1, {st: .06}); endcard(c, u - 1.5, 'Bilgi köşesi › Yürüyüş');
}
var SC = [[0, 4.8, s1], [4.8, 14.4, s2], [14.4, 19.2, s3], [19.2, 43.2, s4], [43.2, 52.8, s5], [52.8, 57.6, s6]]; SC.br = function(t){ return .5 * (1 - ss(t, 54, 54.5)); };
(function(){ var i; for (i = 0; i < 96; i++) if (i < 10 || i >= 88) EV.push([i * BT, 'step', i % 2]); for (i = 0; i < 8; i++) EV.push([4.8 + i * 1.2, 'phase', i]); EV.push([14.4, 'game', 0]); for (i = 1; i < 10; i++) EV.push([19.2 + i * 2.4, 'swipe', i]); for (i = 0; i < 9; i++) EV.push([19.2 + i * 2.4, 'sys', i]); [2.4, 4.8, 7.2].forEach(function(q, n){ EV.push([43.2 + q, 'tap', n]); }); EV.push([52.8, 'end', 0]); })();
