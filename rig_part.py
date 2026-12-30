# -*- coding: utf-8 -*-
# Yürüyen figür modeli (30 Aralık 2026). Yürüyüş ve postür sayfaları ortak kullanır; betikte görünür metin yok.
# Birimler: boy = 1, z yukarı. Ayak yere basarken kaymaz: ayak yolu tanımlı, diz ters kinematikle bulunur.
RIG_JS = r"""
var G = (function(){
  var L1 = .245, L2 = .246, FA = .046, FH = .044, FB = .088, FT = .04;
  function smooth(x){ x = x < 0 ? 0 : x > 1 ? 1 : x; return x * x * (3 - 2 * x); }
  function mix(a, b, k){ return a + (b - a) * k; }
  function tab(T, t){ // çevrimsel, yumuşak ara değer
    t = ((t % 1) + 1) % 1; var n = T.length, i = 0;
    while (i < n - 1 && T[i + 1][0] <= t) i++;
    var a = T[i], b = T[i + 1] || [T[0][0] + 1, T[0][1]], p = T[i - 1] || [T[n - 2][0] - 1, T[n - 2][1]], q = T[i + 2] || [T[1][0] + 1, T[1][1]];
    var h = b[0] - a[0], k = (t - a[0]) / h, m0 = (b[1] - p[1]) / (b[0] - p[0]) * h, m1 = (q[1] - a[1]) / (q[0] - a[0]) * h, k2 = k * k, k3 = k2 * k;
    return (2 * k3 - 3 * k2 + 1) * a[1] + (k3 - 2 * k2 + k) * m0 + (-2 * k3 + 3 * k2) * b[1] + (k3 - k2) * m1;
  }
  var PHI = [[0, 20], [.04, 9], [.08, 0], [.12, 0], [.3, 0], [.36, -3], [.42, -10], [.5, -23], [.56, -42], [.62, -62], [.67, -60], [.74, -36], [.82, -8], [.9, 14], [.96, 21], [1, 20]];
  var DEF = {S: .78, st: .62, A0: .168, roll: 1, hz: .531, bob: .010, lift: .03, lean: 3, kyph: .22, lord: .3, head: 0, arm: 1, belly: 0, elbow: 18};
  function P(o){ var r = {}, k; for (k in DEF) r[k] = DEF[k]; for (k in (o || {})) r[k] = o[k]; return r; }
  function blend(a, b, k){ var r = {}, i; for (i in a) r[i] = typeof a[i] === 'number' ? mix(a[i], b[i], k) : a[i]; return r; }
  function stance(t, p){
    var u = t / p.st * .62, f = tab(PHI, u) * p.roll * Math.PI / 180, x = p.A0 - p.S * t, a, z, w;
    if (f >= 0) { a = x - FA + FA * Math.cos(f) - FH * Math.sin(f); z = FA * Math.sin(f) + FH * Math.cos(f); }
    else { w = -f; a = x + FB - FB * Math.cos(w) + FH * Math.sin(w); z = FB * Math.sin(w) + FH * Math.cos(w); }
    return {x: a, z: z, f: f, toe: f < 0 ? 0 : f, on: 1};
  }
  function foot(t, p){
    t = ((t % 1) + 1) % 1;
    if (t <= p.st) return stance(t, p);
    var s = (t - p.st) / (1 - p.st), a = stance(p.st, p), b = stance(0, p), f = tab(PHI, .62 + s * .38) * p.roll * Math.PI / 180, q = p.S * (1 - p.st), s2 = s * s, s3 = s2 * s;
    var x = (2 * s3 - 3 * s2 + 1) * a.x + (s3 - 2 * s2 + s) * (-.1 * q) + (-2 * s3 + 3 * s2) * b.x + (s3 - s2) * (-.75 * q);
    var z = mix(a.z, b.z, smooth(s)) + p.lift * Math.sin(Math.PI * Math.pow(s, .62)), toe = f * smooth(s * 2.4), r = {x: x, z: z, f: f, toe: toe, on: 0};
    var k = parts(r), lo = Math.min(k.heel[1], k.ball[1], k.tip[1]); if (lo < .006) r.z += .006 - lo;
    return r;
  }
  function parts(o){
    var c = Math.cos(o.f), s = Math.sin(o.f), ct = Math.cos(o.toe), st = Math.sin(o.toe);
    var heel = [o.x - FA * c + FH * s, o.z - FA * s - FH * c], ball = [o.x + FB * c + FH * s, o.z + FB * s - FH * c];
    return {heel: heel, ball: ball, tip: [ball[0] + FT * ct, ball[1] + FT * st]};
  }
  function knee(hx, hz, ax, az){
    var dx = ax - hx, dz = az - hz, d = Math.sqrt(dx * dx + dz * dz), m = L1 + L2 - .0012, k = Math.min(d, m), c = (L1 * L1 + k * k - L2 * L2) / (2 * L1 * k), s = Math.sqrt(Math.max(0, 1 - c * c));
    var ux = dx / d, uz = dz / d; return [hx + L1 * (ux * c - uz * s), hz + L1 * (uz * c + ux * s)];
  }
  function spine(px, pz, p){ // leğenden başa omurga eğrisi
    var pts = [[px, pz]], n = 13, len = .318 / n, x = px, z = pz, i, a, r = Math.PI / 180;
    for (i = 0; i < n; i++) {
      var u = (i + .5) / n, L = Math.sin(Math.PI * Math.min(1, u / .46)), K = Math.sin(Math.PI * Math.max(0, (u - .34) / .66));
      a = p.lean + p.lord * (u < .46 ? 24 * (.23 - u) / .23 : 0) * L * -1.1 - p.lord * 7 * Math.max(0, 1 - u * 1.6) + p.kyph * 58 * Math.max(0, u - .4) * (1.1) - p.kyph * 8 * K;
      x += len * Math.sin(a * r); z += len * Math.cos(a * r); pts.push([x, z]);
    }
    var na = (p.lean * .4 + p.kyph * 24 + p.head * 34) * r, nl = .052; // boyun
    var nk = [x + nl * Math.sin(na), z + nl * Math.cos(na)], ha = (p.head * 6 + p.lean * .3) * r;
    return {pts: pts, neck: nk, hc: [nk[0] + .062 * Math.sin(ha) + .010, nk[1] + .056 * Math.cos(ha)], ha: ha, c7: [x, z]};
  }
  function pose(t, p){
    var a = foot(t, p), b = foot(t + .5, p), hz = p.hz - p.bob * Math.cos(4 * Math.PI * (t - .06)), rot = .016 * (p.S / .78);
    var ha = [rot * Math.cos(2 * Math.PI * t), hz], hb = [-rot * Math.cos(2 * Math.PI * t), hz];
    var ka = knee(ha[0], ha[1], a.x, a.z), kb = knee(hb[0], hb[1], b.x, b.z), sp = spine(0, hz + .018, p);
    var sh = sp.pts[12], sw = 24 * p.arm * (p.S / .78);
    function arm(ph, dx, H){ // karşı bacakla birlikte
      if (H) { var h = H, ax = h[0] - sh[0], az = h[1] - sh[1], d = Math.min(Math.sqrt(ax * ax + az * az), .318), c = (.172 * .172 + d * d - .15 * .15) / (2 * .172 * d), s = Math.sqrt(Math.max(0, 1 - c * c)), q = Math.sqrt(ax * ax + az * az), ux = ax / q, uz = az / q; return {e: [sh[0] + .172 * (ux * c + uz * s), sh[1] + .172 * (uz * c - ux * s)], w: [sh[0] + ux * d, sh[1] + uz * d]}; }
      var A = (-sw * Math.cos(2 * Math.PI * (t + ph)) + 2 + p.lean * .3) * Math.PI / 180, B = A + (p.elbow + 10 * p.arm * Math.max(0, -Math.cos(2 * Math.PI * (t + ph)))) * Math.PI / 180;
      var e = [sh[0] + dx + .172 * Math.sin(A), sh[1] - .012 - .172 * Math.cos(A)]; return {e: e, w: [e[0] + .15 * Math.sin(B), e[1] - .15 * Math.cos(B)]};
    }
    var o = {t: t, p: p, near: {h: ha, k: ka, a: a}, far: {h: hb, k: kb, a: b}, sp: sp, sh: sh, an: arm(0, 0, p.hand || p.handN), af: arm(.5, 0, p.hand), hz: hz};
    var m = [[sp.pts[7], .497], [sp.hc, .081], [o.an.e, .05], [o.af.e, .05]];
    [o.near, o.far].forEach(function(l){ m.push([[mix(l.h[0], l.k[0], .43), mix(l.h[1], l.k[1], .43)], .1]); m.push([[mix(l.k[0], l.a.x, .43), mix(l.k[1], l.a.z, .43)], .0465]); m.push([[l.a.x + .03, l.a.z - .02], .0145]); });
    var X = 0, Z = 0, M = 0; m.forEach(function(q){ X += q[0][0] * q[1]; Z += q[0][1] * q[1]; M += q[1]; }); o.com = [X / M, Z / M];
    return o;
  }
  function angles(o, leg){
    var l = o[leg || 'near'], d = 180 / Math.PI, th = Math.atan2(l.k[0] - l.h[0], l.h[1] - l.k[1]) * d, sh = Math.atan2(l.a.x - l.k[0], l.k[1] - l.a.z) * d;
    return {hip: th + 8, knee: th - sh, ankle: l.a.f * d - sh};
  }
  // ---- çizim
  function curve(c, pts){ // kapalı yumuşak eğri
    var n = pts.length, i, a, b; c.beginPath(); a = pts[n - 1]; b = pts[0]; c.moveTo((a[0] + b[0]) / 2, (a[1] + b[1]) / 2);
    for (i = 0; i < n; i++) { a = pts[i]; b = pts[(i + 1) % n]; c.quadraticCurveTo(a[0], a[1], (a[0] + b[0]) / 2, (a[1] + b[1]) / 2); } c.closePath();
  }
  function limb(c, v, A, B, F, K){
    var dx = B[0] - A[0], dz = B[1] - A[1], d = Math.sqrt(dx * dx + dz * dz) || 1, ux = dx / d, uz = dz / d, nx = -uz, nz = ux, pts = [], i;
    for (i = 0; i < F.length; i++) pts.push(v([A[0] + dx * F[i][0] + nx * F[i][1], A[1] + dz * F[i][0] + nz * F[i][1]]));
    for (i = K.length - 1; i >= 0; i--) pts.push(v([A[0] + dx * K[i][0] - nx * K[i][1], A[1] + dz * K[i][0] - nz * K[i][1]]));
    curve(c, pts); c.fill();
  }
  var TF = [[-.12, .02], [-.04, .046], [.25, .052], [.6, .043], [.9, .033], [1.06, .026], [1.09, .008]], TB = [[-.12, .02], [-.04, .05], [.25, .046], [.6, .036], [.9, .029], [1.06, .022], [1.09, .006]];
  var SF = [[-.08, .02], [0, .031], [.15, .028], [.5, .023], [.85, .0185], [1.04, .018], [1.08, .004]], SB = [[-.08, .018], [0, .027], [.16, .038], [.34, .041], [.6, .027], [.85, .0185], [1.04, .019], [1.08, .004]];
  var UF = [[-.1, .012], [0, .03], [.3, .029], [.8, .022], [1.05, .018], [1.09, .004]], LF = [[-.07, .012], [0, .022], [.25, .024], [.75, .016], [1, .0135], [1.05, .004]];
  function shoe(c, v, o){
    var k = parts(o), f = o.f, co = Math.cos(f), si = Math.sin(f); function q(a, h){ return v([o.x + a * co - h * si, o.z + a * si + h * co]); }
    var t = k.tip, b = k.ball, ct = Math.cos(o.toe), st = Math.sin(o.toe); function r(a, h){ return v([b[0] + a * ct - h * st, b[1] + a * st + h * ct]); }
    curve(c, [q(-.024, .012), q(-.044, -.012), q(-.052, -.03), q(-.046, -FH), q(-.02, -FH), q(.03, -FH + .003), q(FB, -FH), r(.02, 0), r(FT + .004, 0), r(FT + .008, .012), r(FT - .008, .022), r(.004, .029), q(.06, -.006), q(.026, .014), q(0, .02)]); c.fill();
  }
  function torso(c, v, o){
    var s = o.sp.pts, n = s.length - 1, p = o.p, F = [.062, .064, .064, .062, .058, .057, .06, .066, .07, .068, .06, .05, .04, .032], B = [.06, .068, .062, .05, .043, .042, .045, .051, .055, .056, .053, .048, .041, .03], f = [], b = [], i;
    for (i = 0; i <= n; i++) { var a = s[Math.max(0, i - 1)], e = s[Math.min(n, i + 1)], dx = e[0] - a[0], dz = e[1] - a[1], d = Math.sqrt(dx * dx + dz * dz), bl = p.belly * .05 * Math.exp(-Math.pow((i - 4) / 2.4, 2)); f.push(v([s[i][0] + dz / d * (F[i] * .95 + bl), s[i][1] - dx / d * (F[i] * .95 + bl)])); b.push(v([s[i][0] - dz / d * B[i], s[i][1] + dx / d * B[i]])); }
    var N = o.sp.neck, pb = v([s[0][0] - .03, s[0][1] - .055]), pf = v([s[0][0] + .045, s[0][1] - .05]);
    curve(c, [pf].concat(f, [v([N[0] + .024, N[1] - .012]), v([N[0] + .024, N[1] + .014]), v([N[0] - .026, N[1] + .02]), v([N[0] - .028, N[1] - .012])], b.reverse(), [pb])); c.fill();
  }
  function head(c, v, o){
    var h = o.sp.hc, a = o.sp.ha, ca = Math.cos(a), sa = Math.sin(a); function q(x, z){ return v([h[0] + x * ca + z * sa, h[1] - x * sa + z * ca]); }
    curve(c, [q(-.012, .064), q(-.042, .05), q(-.058, .02), q(-.052, -.014), q(-.034, -.036), q(-.02, -.058), q(.012, -.062), q(.034, -.06), q(.044, -.046), q(.045, -.03), q(.051, -.018), q(.058, -.008), q(.05, .006), q(.049, .03), q(.03, .055)]); c.fill();
  }
  function side(c, v, l){ limb(c, v, l.h, l.k, TF, TB); limb(c, v, l.k, [l.a.x, l.a.z], SF, SB); shoe(c, v, l.a); }
  function armD(c, v, o, a){ limb(c, v, [o.sh[0], o.sh[1] - .012], a.e, UF, UF); limb(c, v, a.e, a.w, LF, LF); var dx = a.w[0] - a.e[0], dz = a.w[1] - a.e[1], d = Math.sqrt(dx * dx + dz * dz); limb(c, v, a.w, [a.w[0] + dx / d * .055, a.w[1] + dz / d * .055], [[-.3, .008], [.1, .013], [.6, .017], [1.05, .012], [1.15, .003]], [[-.3, .008], [.1, .013], [.6, .016], [1.05, .011], [1.15, .003]]); }
  function body(c, v, o, st){ // st: {near, far, mid}
    c.fillStyle = st.far; armD(c, v, o, o.af); side(c, v, o.far);
    c.fillStyle = st.near; side(c, v, o.near); torso(c, v, o); head(c, v, o);
    if (st.arm) { c.fillStyle = st.arm; armD(c, v, o, o.an); }
  }
  function line(c, v, A, B, w, col){ var a = v(A), b = v(B); c.strokeStyle = col; c.lineWidth = w; c.lineCap = 'round'; c.beginPath(); c.moveTo(a[0], a[1]); c.lineTo(b[0], b[1]); c.stroke(); }
  function dot(c, v, A, r, col){ var a = v(A); c.fillStyle = col; c.beginPath(); c.arc(a[0], a[1], r, 0, 7); c.fill(); }
  function bones(c, v, o, k, col, only){
    c.globalAlpha = .9; var s = o.sp.pts, i; [o.far, o.near].forEach(function(l, j){ if (only && !j) return; c.globalAlpha = j ? .95 : .4; line(c, v, l.h, l.k, .011 * k, col); line(c, v, l.k, [l.a.x, l.a.z], .009 * k, col); var q = parts(l.a); line(c, v, [l.a.x, l.a.z], [mix(l.a.x, q.ball[0], .92), mix(l.a.z, q.ball[1], .8)], .006 * k, col); [l.h, l.k, [l.a.x, l.a.z]].forEach(function(J, n){ dot(c, v, J, (n ? .0125 : .017) * k, col); }); });
    c.globalAlpha = .95; for (i = 0; i < s.length; i++) { var a = s[Math.max(0, i - 1)], b = s[Math.min(s.length - 1, i + 1)], dx = b[0] - a[0], dz = b[1] - a[1], d = Math.sqrt(dx * dx + dz * dz), w = .017 - i * .0006; line(c, v, [s[i][0] - .012 - dz / d * w * .7, s[i][1] + dx / d * w * .7], [s[i][0] - .012 + dz / d * w * .7, s[i][1] - dx / d * w * .7], .0125 * k, col); }
    var N = o.sp.neck, C = o.sp.c7; for (i = 1; i < 4; i++) dot(c, v, [mix(C[0], N[0], i / 3.4) - .006, mix(C[1], N[1], i / 3.4)], .008 * k, col); c.globalAlpha = 1;
  }
  // kas etkinliği (0–1): yaklaşık zamanlama
  var MUS = {gl: [[0, .9], [.06, 1], [.14, .5], [.25, .05], [.85, .02], [.93, .5], [1, .9]], qd: [[0, .7], [.08, 1], [.16, .6], [.26, .08], [.5, .04], [.58, .3], [.66, .08], [.88, .05], [.95, .5], [1, .7]], hm: [[0, .8], [.07, .5], [.16, .1], [.7, .03], [.82, .4], [.92, 1], [1, .8]], ta: [[0, 1], [.07, .9], [.14, .1], [.5, .03], [.6, .5], [.68, .8], [.8, .5], [.92, .7], [1, 1]], cf: [[0, .02], [.1, .1], [.2, .4], [.32, .65], [.45, 1], [.52, .7], [.58, .1], [.7, .02], [1, .02]], ip: [[0, .02], [.4, .05], [.52, .6], [.62, 1], [.72, .6], [.8, .05], [1, .02]]};
  function musc(t){ var r = {}, k; for (k in MUS) r[k] = Math.max(0, Math.min(1, tab(MUS[k], t))); return r; }
  function glow(c, v, A, B, f0, f1, off, w, k, a){ // iki nokta arasında kas ışığı
    if (a < .04) return; var dx = B[0] - A[0], dz = B[1] - A[1], d = Math.sqrt(dx * dx + dz * dz), nx = -dz / d * off, nz = dx / d * off, p = v([A[0] + dx * f0 + nx, A[1] + dz * f0 + nz]), q = v([A[0] + dx * f1 + nx, A[1] + dz * f1 + nz]);
    c.save(); c.globalCompositeOperation = 'lighter'; c.lineCap = 'round'; [[2, .13], [1.25, .24], [.6, .42]].forEach(function(s){ c.strokeStyle = 'rgba(236,112,36,' + (a * s[1]).toFixed(3) + ')'; c.lineWidth = w * k * s[0]; c.beginPath(); c.moveTo(p[0], p[1]); c.lineTo(q[0], q[1]); c.stroke(); }); c.restore();
  }
  function muscles(c, v, o, k, t){
    var m = musc(t), l = o.near, A = [l.a.x, l.a.z];
    glow(c, v, l.h, l.k, .2, .85, .022, .026, k, m.qd); glow(c, v, l.h, l.k, .25, .88, -.022, .022, k, m.hm);
    glow(c, v, [l.h[0] - .035, l.h[1] + .04], [l.h[0] - .036, l.h[1] - .035], 0, 1, 0, .044, k, m.gl);
    glow(c, v, l.k, A, .15, .75, .014, .014, k, m.ta); glow(c, v, l.k, A, .1, .5, -.02, .03, k, m.cf);
    glow(c, v, [l.h[0] + .012, l.h[1] + .075], [mix(l.h[0], l.k[0], .16) + .008, mix(l.h[1], l.k[1], .16)], 0, 1, 0, .022, k, m.ip);
  }
  function fit(cv, H){ // ekran yoğunluğu
    var r = cv.getBoundingClientRect(), d = Math.min(2, window.devicePixelRatio || 1), w = Math.max(280, r.width), h = H || r.height; if (cv.width !== Math.round(w * d) || cv.height !== Math.round(h * d)) { cv.width = Math.round(w * d); cv.height = Math.round(h * d); } var c = cv.getContext('2d'); c.setTransform(d, 0, 0, d, 0, 0); return {c: c, w: w, h: h, d: d};
  }
  var TOES = [[-.135, .845, .033], [-.086, .888, .035], [-.032, .92, .038], [.028, .943, .041], [.104, .945, .058]];
  function plant(c, x, y, s, o){ // taban izi ve basınç haritası; o: {arch: -1 yüksek … 0 … 1 düz, w: {heel, mid, m5, m3, m1, toe}, flip, cop, line}
    var a = o.arch || 0, f = o.flip ? -1 : 1, q = function(u, v){ return [x + u * s * f, y - v * s]; }, i, d = Math.max(0, a), e = Math.max(0, -a);
    var O = [[-.05, .0], [-.115, .035], [-.15, .12], [-.146, .24], [-.128 + .03 * e, .37], [-.146, .5], [-.176, .63], [-.17, .73], [-.115, .8], [-.02, .845], [.09, .86], [.155, .8], [.168, .71], [.145, .61], [.075 + .07 * d - .06 * e, .5], [.05 + .09 * d - .09 * e, .38], [.075 + .04 * d - .03 * e, .26], [.104, .14], [.085, .05], [.03, .0]].map(function(k){ return q(k[0], k[1]); });
    function shape(){ curve(c, O); TOES.forEach(function(t){ var p = q(t[0], t[1]); c.moveTo(p[0] + t[2] * s, p[1]); c.ellipse(p[0], p[1], t[2] * s * .92, t[2] * s * 1.15, 0, 0, 7); }); }
    c.save(); shape(); c.fillStyle = 'rgba(143,164,118,.2)'; c.fill('nonzero'); c.clip();
    var W = o.w || {}, B = [['heel', -.022, .12, .15], ['mid', -.09 + .06 * d, .37, .13], ['mid', .02 + .05 * d, .42, .1 * (d > 0 ? 1.2 : .4)], ['m5', -.12, .64, .1], ['m3', -.025, .72, .12], ['m1', .1, .73, .105], ['toe', .104, .945, .075], ['toe', .02, .93, .05]];
    B.forEach(function(b, n){ var k = (W[b[0]] || 0) * (n === 2 ? d : 1); if (k < .02) return; var p = q(b[1], b[2]), r = b[3] * s * (.75 + .55 * k), g = c.createRadialGradient(p[0], p[1], 0, p[0], p[1], r); g.addColorStop(0, k > .8 ? 'rgba(236,84,48,.95)' : k > .5 ? 'rgba(240,150,52,.92)' : 'rgba(226,190,90,.8)'); g.addColorStop(.42, 'rgba(236,150,56,' + .62 * k + ')'); g.addColorStop(.75, 'rgba(190,190,90,' + .3 * k + ')'); g.addColorStop(1, 'rgba(143,164,118,0)'); c.fillStyle = g; c.beginPath(); c.arc(p[0], p[1], r, 0, 7); c.fill(); });
    c.restore(); shape(); c.strokeStyle = o.line || 'rgba(236,229,207,.45)'; c.lineWidth = 1.3; c.stroke();
    if (o.cop) { var C = [[-.02, .06], [-.035, .2], [-.06, .4], [-.045, .6], [.02, .74], [.09, .9]]; c.strokeStyle = '#ece5cf'; c.lineWidth = 2.4; c.lineCap = 'round'; c.setLineDash([1, 6]); c.beginPath(); C.forEach(function(k, n){ var p = q(k[0], k[1]); c[n ? 'lineTo' : 'moveTo'](p[0], p[1]); }); c.stroke(); c.setLineDash([]); var u = o.cop * 5, n = Math.min(4, Math.floor(u)), p2 = q(mix(C[n][0], C[n + 1][0], u - n), mix(C[n][1], C[n + 1][1], u - n)); c.fillStyle = '#fff6dc'; c.beginPath(); c.arc(p2[0], p2[1], 5, 0, 7); c.fill(); }
  }
  var off = null;
  function layer(f, al, fn, sh){ // saydam ama tek parça siluet
    off = off || document.createElement('canvas'); var W = Math.round(f.w * f.d), H = Math.round(f.h * f.d); if (off.width !== W || off.height !== H) { off.width = W; off.height = H; } var o = off.getContext('2d'); o.setTransform(f.d, 0, 0, f.d, 0, 0); o.clearRect(0, 0, f.w, f.h); fn(o);
    var c = f.c; c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = al; if (sh) { c.shadowColor = sh; c.shadowBlur = 26 * f.d; } c.drawImage(off, 0, 0); c.restore();
  }
  function at(o, i, dx){ // omurga boyunca nokta: i = 0 (leğen) – 13 (boyun), dx öne
    var s = o.sp.pts, n = Math.max(0, Math.min(s.length - 2, Math.floor(i))), k = i - n, a = s[n], b = s[Math.min(s.length - 1, n + 1)], d = Math.sqrt(Math.pow(b[0] - a[0], 2) + Math.pow(b[1] - a[1], 2)) || 1; return [mix(a[0], b[0], k) + (b[1] - a[1]) / d * dx, mix(a[1], b[1], k) - (b[0] - a[0]) / d * dx];
  }
  function loop(cv, fn){ // yalnızca görünürken çalışır
    var on = false, last = 0, id = 0; function tick(ts){ id = 0; if (!on || document.hidden) return; var dt = Math.min(.05, (ts - last) / 1000 || 0); last = ts; fn(dt); id = requestAnimationFrame(tick); }
    function go(){ if (!id && on && !document.hidden) { last = performance.now(); id = requestAnimationFrame(tick); } }
    if ('IntersectionObserver' in window) new IntersectionObserver(function(e){ on = e[e.length - 1].isIntersecting; go(); }, {rootMargin: '80px'}).observe(cv); else { on = true; go(); }
    document.addEventListener('visibilitychange', go); window.addEventListener('resize', function(){ fn(0); }); fn(0);
  }
  var still = !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  return {spine: spine, knee: knee, limb: limb, P: P, plant: plant, layer: layer, at: at, side: side, torso: torso, head: head, armD: armD, blend: blend, pose: pose, parts: parts, angles: angles, body: body, bones: bones, muscles: muscles, musc: musc, line: line, dot: dot, fit: fit, loop: loop, still: still, mix: mix, smooth: smooth, tab: tab, glow: glow, curve: curve, foot: foot};
})();
"""
