// Ortak film araçları: 1080x1920, her kare yalnızca zamana bağlı.
var W = 1080, H = 1920, FPS = 30;
var C = {ink: '#f5eed9', soft: '#d3cfb8', mut: '#9da58c', gold: '#e2ab47', foil: '#f3c566', sage: '#8fa476', dark: '#182316', red: '#f0683c', grn: '#b9d69a'};
(function(){ var s = 7; Math.random = function(){ s |= 0; s = s + 0x6D2B79F5 | 0; var t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; })();
function cl(x, a, b){ return x < a ? a : x > b ? b : x; }
function ss(x, a, b){ x = cl((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x); }
function eo(x){ x = cl(x, 0, 1); return 1 - Math.pow(1 - x, 3); }
function eb(x){ x = cl(x, 0, 1) - 1; return x * x * (2.70158 * x + 1.70158) + 1; }
function mx(a, b, k){ return a + (b - a) * k; }
function fr(x){ return x - Math.floor(x); }
function mk(w, h){ var c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
function font(z, f, w){ return (w || (f === 'M' ? 400 : 500)) + ' ' + z + 'px ' + (f === 'M' ? 'Marcellus' : 'Figtree'); }
function wrap(c, s, m){ var out = []; s.split('\n').forEach(function(p){ var l = ''; p.split(' ').forEach(function(x){ var n = l ? l + ' ' + x : x; if (l && c.measureText(n.replace(/\*/g, '')).width > m) { out.push(l); l = x; } else l = n; }); out.push(l); }); return out; }
// kelime kelime beliren yazı; *kelime* altın olur. o: {f, w, c, al, m(genişlik), lh, out(sönme anı), st(kelime aralığı), a}
function wr(c, s, x, y, z, u, o){
  o = o || {}; if (u < 0) return y; c.save(); c.font = font(z, o.f || 'M', o.w); c.letterSpacing = (o.ls || 0) + 'px'; c.textBaseline = 'alphabetic'; c.textAlign = 'left';
  var L = wrap(c, s, o.m || 900), lh = z * (o.lh || 1.16), n = 0, A0 = c.globalAlpha * (o.a == null ? 1 : o.a), ex = o.out ? ss(u, o.out, o.out + .3) : 0, sp = c.measureText(' ').width; if (ex >= 1) { c.restore(); return y; }
  L.forEach(function(l, li){ var w = c.measureText(l.replace(/\*/g, '')).width, px = o.al === 'left' ? x : o.al === 'right' ? x - w : x - w / 2; l.split(' ').forEach(function(q){ var g = q.indexOf('*') >= 0, t = q.replace(/\*/g, ''), k = o.st === 0 ? 1 : eo((u - n * (o.st || .06)) / .42); n++; c.globalAlpha = A0 * k * (1 - ex); c.fillStyle = g ? (o.hc || C.foil) : (o.c || C.ink); c.shadowColor = 'rgba(10,16,9,.7)'; c.shadowBlur = z * .22; c.fillText(t, px, y + li * lh + (1 - k) * z * .42 - ex * z * .3); px += c.measureText(t).width + sp; }); });
  c.restore(); return y + (L.length - 1) * lh;
}
function rr(c, x, y, w, h, r){ c.beginPath(); c.roundRect(x, y, w, h, r); }
function gl(c, x, y, r, col, a){ if (a < .01) return; var g = c.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, 'rgba(' + col + ',' + a + ')'); g.addColorStop(1, 'rgba(' + col + ',0)'); c.fillStyle = g; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); }
function lin(c, x0, y0, x1, y1, w, col){ c.strokeStyle = col; c.lineWidth = w; c.lineCap = 'round'; c.beginPath(); c.moveTo(x0, y0); c.lineTo(x1, y1); c.stroke(); }
// zemin
var BG = mk(W, H); (function(){ var c = BG.getContext('2d'), g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#1b2718'); g.addColorStop(.5, '#1d2a1a'); g.addColorStop(1, '#141d12'); c.fillStyle = g; c.fillRect(0, 0, W, H); g = c.createRadialGradient(W * .5, H * .3, 0, W * .5, H * .3, 900); g.addColorStop(0, 'rgba(143,164,118,.20)'); g.addColorStop(1, 'rgba(143,164,118,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); g = c.createRadialGradient(W * .5, H * .78, 0, W * .5, H * .78, 760); g.addColorStop(0, 'rgba(226,171,71,.15)'); g.addColorStop(1, 'rgba(226,171,71,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); })();
var DU = []; for (var i_ = 0; i_ < 60; i_++) DU.push([Math.random() * W, Math.random() * H, .6 + Math.random() * 2.4, Math.random() * 6.28, 8 + Math.random() * 26]);
var SH = mk(540, 960); (function(){ var c = SH.getContext('2d'); c.filter = 'blur(26px)'; [[150, 60, 260], [300, 44, 330], [420, 90, 180]].forEach(function(q){ var g = c.createLinearGradient(0, 0, 0, 900); g.addColorStop(0, 'rgba(243,214,150,.55)'); g.addColorStop(1, 'rgba(243,214,150,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(q[0], -60); c.lineTo(q[0] + q[1], -60); c.lineTo(q[0] + q[1] - 40 + q[2] * .7, 940); c.lineTo(q[0] - 160 + q[2] * .3, 940); c.fill(); }); })();
function bg(c, t){ c.drawImage(BG, 0, 0); c.save(); c.globalCompositeOperation = 'lighter'; c.globalAlpha = .11 + .04 * Math.sin(t * .7); c.drawImage(SH, -120 + 90 * Math.sin(t * .13), -40, W * 1.15, H * 1.05); c.globalAlpha = .07; c.translate(W, 0); c.scale(-1, 1); c.drawImage(SH, -60 + 110 * Math.sin(t * .1 + 2), -40, W * 1.1, H * .9); c.restore(); DU.forEach(function(d){ var y = (d[1] - t * d[4]) % H; if (y < 0) y += H; c.fillStyle = 'rgba(243,214,150,' + (.10 + .16 * (1 + Math.sin(t * 1.1 + d[3])) / 2) + ')'; c.beginPath(); c.arc(d[0] + Math.sin(t * .5 + d[3]) * 14, y, d[2], 0, 7); c.fill(); }); }
function brand(c, a){ c.save(); c.globalAlpha = a; c.drawImage(IMG.logo, W / 2 - 27, 1604, 54, 44.6); c.font = font(27, 'F', 500); c.letterSpacing = '1.5px'; c.textAlign = 'center'; c.fillStyle = C.soft; c.fillText('drihsaneren.com', W / 2, 1686); c.restore(); }
function endcard(c, u, sub){ var k = eo(u / .8); c.save(); c.globalAlpha = k; gl(c, W / 2, 1290, 330, '226,171,71', .16 * k); c.drawImage(IMG.logo, W / 2 - 92, 1210 + (1 - k) * 30, 184, 152); c.restore(); wr(c, 'drihsaneren.com', W / 2, 1436, 50, u - .25, {f: 'F', w: 500, ls: 2, c: C.ink}); if (sub) wr(c, sub, W / 2, 1496, 35, u - .5, {f: 'F', c: C.mut}); }
// parmak: ucu (x, y); p = basma 0–1
var HANDP = new Path2D('M-23 14a23 23 0 0 1 46 0V124q9-16 28-11q15 4 15 20q11-11 26-4q13 6 12 22q13-8 24 2q9 9 7 28L128 244q-6 74-62 92H-8q-32-9-50-46L-102 206q-11-23 8-32q17-7 32 11L-23 226Z');
function hand(c, x, y, p, a){ if (a < .01) return; c.save(); c.globalAlpha = a; if (p > .02) { c.strokeStyle = 'rgba(243,197,102,' + (.9 * p) + ')'; c.lineWidth = 5; c.beginPath(); c.arc(x, y, 34 + 26 * p, 0, 7); c.stroke(); gl(c, x, y, 90, '243,197,102', .5 * p); } c.translate(x, y + 6 + (1 - p) * 16); c.rotate(-.32); c.scale(.86 - .05 * p, .86 - .05 * p); c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = 26; c.shadowOffsetY = 12; c.fillStyle = '#f2ead2'; c.fill(HANDP); c.shadowColor = 'transparent'; c.strokeStyle = 'rgba(70,58,30,.55)'; c.lineWidth = 3; c.stroke(HANDP); c.strokeStyle = 'rgba(70,58,30,.35)'; [[23, 124, 23, 178], [66, 134, 66, 184], [104, 152, 102, 192]].forEach(function(l){ c.beginPath(); c.moveTo(l[0], l[1]); c.lineTo(l[2], l[3]); c.stroke(); }); c.beginPath(); c.arc(0, 14, 13, 3.5, 5.9); c.stroke(); c.restore(); }
function rip(c, x, y, u, col){ if (u < 0 || u > .8) return; for (var i = 0; i < 2; i++) { var k = eo((u - i * .1) / .7); if (k <= 0) continue; c.strokeStyle = 'rgba(' + (col || '243,197,102') + ',' + (1 - k) * .9 + ')'; c.lineWidth = 7 * (1 - k) + 1; c.beginPath(); c.arc(x, y, 20 + k * 130, 0, 7); c.stroke(); } }
// düğme
function pill(c, s, x, y, w, h, on, o){ o = o || {}; c.save(); c.globalAlpha *= o.a == null ? 1 : o.a; var k = o.p ? 1 - .05 * o.p : 1; c.translate(x, y); c.scale(k, k); rr(c, -w / 2, -h / 2, w, h, o.r == null ? h / 2 : o.r); c.fillStyle = on > 0 ? 'rgba(' + (o.on || '226,171,71') + ',' + (.16 + .84 * on) + ')' : 'rgba(24,35,22,.72)'; c.fill(); c.lineWidth = 2.5; c.strokeStyle = o.b || 'rgba(226,171,71,.6)'; c.stroke(); c.font = font(o.z || 38, 'F', on > .5 ? 600 : 500); c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = on > .5 ? (o.oc || '#1b2718') : C.soft; c.fillText(s, 0, 3); c.restore(); }
function tag(c, s, x, y, a, z){ c.save(); c.globalAlpha *= a; c.font = font(z || 30, 'F', 500); var w = c.measureText(s).width + 44; rr(c, x - w / 2, y - 27, w, 54, 27); c.strokeStyle = 'rgba(226,171,71,.55)'; c.lineWidth = 2; c.stroke(); c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = C.foil; c.fillText(s, x, y + 2); c.restore(); }
function sub(c, x, y, w, h, s, fn){ c.save(); c.translate(x, y); c.scale(s, s); fn({c: c, w: w / s, h: h / s, d: s}); c.restore(); }
function fade(c, y0, y1, up){ var g = c.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, 'rgba(25,36,22,' + (up ? 1 : 0) + ')'); g.addColorStop(1, 'rgba(25,36,22,' + (up ? 0 : 1) + ')'); c.fillStyle = g; c.fillRect(0, Math.min(y0, y1), W, Math.abs(y1 - y0)); }
function topfade(c, a, b){ var g = c.createLinearGradient(0, 0, 0, b); g.addColorStop(0, 'rgba(27,39,24,1)'); g.addColorStop(a / b, 'rgba(27,39,24,.94)'); g.addColorStop(1, 'rgba(27,39,24,0)'); c.fillStyle = g; c.fillRect(0, 0, W, b); }
// sahneler: [başlangıç, bitiş, çizim(c, u, süre)], geçişler .4 sn iç içe
var X1 = mk(W, H), X2 = mk(W, H), TR = .4;
function film(cv, S, t){
  var c = cv.getContext('2d'); bg(c, t); var act = S.filter(function(s){ return t >= s[0] - TR / 2 && t < s[1] + TR / 2 || (s[0] === 0 && t < TR); });
  act.forEach(function(s, i){ var u = t - s[0], a = s[0] === 0 ? 1 : ss(t, s[0] - TR / 2, s[0] + TR / 2), b = s === S[S.length - 1] ? 1 : 1 - ss(t, s[1] - TR / 2, s[1] + TR / 2), al = a * b;
    if (al > .995) { c.save(); s[2](c, u, s[1] - s[0]); c.restore(); return; }
    var x = i ? X2 : X1, k = x.getContext('2d'); k.setTransform(1, 0, 0, 1, 0, 0); k.clearRect(0, 0, W, H); k.save(); s[2](k, u, s[1] - s[0]); k.restore(); var z = b < 1 ? 1 + .1 * (1 - b) : .93 + .07 * a; c.save(); c.globalAlpha = al; c.translate(W / 2, H * .46); c.scale(z, z); c.drawImage(x, -W / 2, -H * .46); c.restore(); });
  brand(c, S.br ? S.br(t) : .5);
}
