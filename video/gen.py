# film1.js / film2.js / film3.js -> film1.html ... (site kaynağındaki çizim kodunu kullanır)
import base64, re, sys, json, os
K='/home/claude/kaynak/'; R='/home/claude/drihsaneren.github.io/'
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
ns={}; exec(open(K+'rig_part.py',encoding='utf-8').read(),ns); RIG=ns['RIG_JS']
RIG=RIG.replace("c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = al;","c.save(); c.globalAlpha = al;").replace("c.drawImage(off, 0, 0);","c.drawImage(off, 0, 0, f.w, f.h);"); assert "drawImage(off, 0, 0, f.w" in RIG
rd=lambda f:open(K+f,encoding='utf-8').read()
def cut(s,a,z): i=s.index(a); return s[i:s.index(z,i)]
# yürümenin etkisi: organlar
y2=rd('yp2_part.py'); body=cut(y2,"    var hc = o.sp.hc, B = ","    c.restore();\n  }\n  bt.forEach"); glf=cut(y2,"  function gl(c, p, r, col, a)","  function draw(dt)")
WH="var WHD = (function(){ var P = G.P({S: .74}), seed = []; for (var i = 0; i < 46; i++) seed.push([Math.random(), Math.random(), Math.random()]);\n"+glf+"""
  return function(F, t, e, Z, FY, oc){ var c = F.c, w = F.w, h = F.h, gy = h - 34, K0 = Math.min((h - 58) / 1.06, w * .95), K = K0 * Z, cx = oc || w / 2, i, p, T = t * 6.283, dt = 1; gy = G.mix(gy - FY * K0, h * .5, Math.min(1, (Z - 1) * 2.4)) + FY * K; var o = G.pose(t, P), v = function(q){ return [cx + q[0] * K, gy - q[1] * K]; };
    for (i = 1; i < 5; i++) { c.strokeStyle = 'rgba(226,171,71,' + (.13 - i * .02) + ')'; c.lineWidth = 1; c.beginPath(); c.ellipse(cx, gy, K * (.22 + i * .26), K * (.03 + i * .03), 0, 0, 7); c.stroke(); }
    for (i = -9; i < 10; i++) { var gx = cx + (((i * .2 - (t * P.S) % .2)) * K), ga = Math.max(0, 1 - Math.abs(gx - cx) / (w * .5)); c.fillStyle = 'rgba(236,229,207,' + .35 * ga + ')'; c.fillRect(gx, gy, K * .1, 2); }
    var all = e.age; G.layer(F, .55 + .2 * all, function(x){ G.body(x, v, o, {near: '#8fa476', far: '#43543c', arm: '#9bb082'}); }, 'rgba(226,171,71,' + (.4 + .5 * all) + ')');
    c.globalAlpha = .35; G.bones(c, v, o, K, 'rgba(240,234,214,.6)', false); c.globalAlpha = 1;
"""+body+"    c.restore(); return {o: o, v: v, K: K}; }; })();\n"
# denge laboratuvarı
y3=rd('yp3_part.py'); h=cut(y3,"    var f = G.fit(cv), c = f.c, w = f.w, h = f.h, gy = h - 56","  }\n  box.addEventListener")
h=h.replace("var f = G.fit(cv), c = f.c","var c = f.c").replace("c.clearRect(0, 0, w, h);","").replace("draw.lo","st.lo").replace("draw.hi","st.hi")
HW="var HWD = (function(){ var A, W, C, st = {}; "+cut(y3,"  var BASE = G.P(","  function ui()").replace("p.up = up; return p;","p.lean += 9 * (1 - Math.min(1, W * .75 + C * .7 + A * .35)); p.head += .12 * (1 - Math.min(1, W + C)); return p;")+"  return function(f, t, dt, a_, w_, c_){ A = a_; W = w_; C = c_;\n"+h+"    return {inn: inn, o: o, v: v}; }; })();\n"
# duruş
y5=rd('yp5_part.py'); s=cut(y5,"    var f = G.fit(cv), c = f.c, w = f.w, h = f.h, gy = h - 26","  }\n  function toR()").replace("var f = G.fit(cv), c = f.c","var c = f.c").replace("c.clearRect(0, 0, w, h);","")
s=s.replace("K = (h - 48) / 1.05, cx = w * .5","K = f.K || (h - 48) / 1.05, cx = f.cx || w * .5").replace("gy = h - 26","gy = f.gy || h - 26").replace("arm: 0,","arm: 0, handN: f.hand,").replace("G.armD(c, v, o, {e: [o.sh[0] - .012 + br * .002, o.sh[1] - .184], w: [o.sh[0] + .02, o.sh[1] - .33]});","G.armD(c, v, o, f.hand ? o.an : {e: [o.sh[0] - .012 + br * .002, o.sh[1] - .184], w: [o.sh[0] + .02, o.sh[1] - .33]});")
s=re.sub(r"    c\.strokeStyle = 'rgba\(236,229,207,\.07\)'.*?\n","    if (f.grid !== 0) { c.strokeStyle = 'rgba(236,229,207,.06)'; c.lineWidth = 1; for (i = -8; i < 9; i++) { c.beginPath(); c.moveTo(cx + i * K * .1, gy - K * 1.04); c.lineTo(cx + i * K * .1, gy); c.stroke(); } for (i = 0; i < 11; i++) { c.beginPath(); c.moveTo(cx - K * .8, gy - i * K * .1); c.lineTo(cx + K * .8, gy - i * K * .1); c.stroke(); } }\n",s,count=1)
s=s.replace("    // denge çizgisi: ayak bileğinin biraz önünden\n","    if (f.line === 0) return {o: o, v: v, K: K};\n")
PO="var POD = (function(){ var cur, t; "+cut(y5,"  function mus(c, v","  function draw(dt)")+"  return function(f, T, C_){ t = T; cur = C_; var i, kn = 0, br;\n"+s+"    return {o: o, v: v, K: K, m: [mA, mB, mC]}; }; })();\n"
# core kutusu, vinç
y6=rd('yp6_part.py'); s=cut(y6,"    var f = G.fit(ca)","  }\n  ba.forEach").replace("var f = G.fit(ca), c = f.c","var c = f.c").replace("c.clearRect(0, 0, w, h);","").replace("cx = w / 2","cx = f.cx || w / 2")
CO="var COD = (function(){ var t, e; "+cut(y6,"  var P = G.P({S: .0001","  function draw(dt)")+"  return function(f, T, E){ t = T; e = E;\n"+s+"    return {o: o, v: v, K: K, top: top, bot: bot}; }; })();\n"
s=cut(y6,"var x = Math.min(1, u), f = G.fit(cb)","    [tr, de, mv].forEach(function(a, n){ sq[n]").replace("f = G.fit(cb), c = f.c","c = f.c").replace("c.clearRect(0, 0, w, h);","").replace("cx = nar ? w * .24 : w * .3","cx = w * .19").replace("nar = w < 640","nar = 1").replace("var X = nar ? w * .56 : w * .5","var X = w * .385").replace("Math.min(W / .98, h * .92)","Math.min(W / 1.0, h * .92)")
CR="var CRD = (function(){ "+cut(y6,"P2 = G.P({S: .0001","\n  function bump").rstrip(';').replace("P2 =","var P2 =",1)+";"+cut(y6,"  function bump(","  function draw2(dt)")+"  return function(f, u){\n"+s+"    return [tr, de, mv]; }; })();\n"
# servis
y7=rd('yp7_part.py'); s=cut(y7,"    var f = G.fit(cv), c = f.c, w = f.w, h = f.h, gy = h - 22","    var mp = [0, 0, 1").replace("var f = G.fit(cv), c = f.c","var c = f.c").replace("c.clearRect(0, 0, w, h);","").replace("performance.now()","(T0 * 1000)").replace("if (t < .62 || t < .9) {","if (!f.nb && t < .9) {").replace("if (t > .62 && t < .85) for","if (!f.nb && t > .62 && t < .85) for").replace("cx = w * .42","cx = f.cx || w * .42").replace("n < 26; n++) { var a = t - n * .0085, b = a + .0085;","n < 78; n++) { var a = t - n * .00285, b = a + .00285;").replace("(1 - n / 26)","(1 - n / 78)").replace("(1 - n / 30)","(1 - n / 90)").replace("c.lineCap = 'round'; for (n = 1;","c.lineCap = 'butt'; for (n = 1;").replace("K = Math.min((h - 34) / 1.58, w * .7)","K = f.K || Math.min((h - 34) / 1.58, w * .7)")
KZ="var KZD = (function(){ var t, CU, T0, sd = []; for (var si = 0; si < 40; si++) sd.push([Math.random(), Math.random(), Math.random()]);\n"+cut(y7,"  function key(T, x)","  function draw(dt)")+"  return function(f, T, cu, tt){ t = T; CU = cu; T0 = tt;\n"+s+"    return {o: o, v: v, K: K, B: B, act: act, on: on}; }; })();\n"
# atlas çizimleri
cz={}; exec(rd('yp8_cizim.py'),cz); y8=rd('yp8_part.py'); css=re.search(r"  (#op \.bd\{.*)\n",y8).group(1).replace('#op ',''); defs=re.search(r"<defs>.*?</defs>",y8,re.S).group(0)
names=dict(re.findall(r'^ \("(\w+)", "\w+", "\w", T\("([^"]+)"',y8,re.M))
def svg(x): return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240" width="960" height="960"><style>'+css+'</style>'+defs+x+'</svg>'
AT={k:[svg(a),svg(d),names.get(k,k)] for k,(a,d) in cz['D'].items()}
FULL='<svg xmlns="http://www.w3.org/2000/svg" viewBox="30 -14 180 532" width="720" height="2128"><style>'+css+'</style>'+defs+cz['full']()+'</svg>'
n=sys.argv[1]
extra="var ATL = "+json.dumps(AT,ensure_ascii=False)+", FULLS = "+json.dumps(FULL)+";\n" if n=='3' else ''
html=f'''<!doctype html><meta charset="utf-8"><style>@font-face{{font-family:Marcellus;src:url(data:font/ttf;base64,{b(R+"Marcellus-Regular.ttf")})}}@font-face{{font-family:Figtree;font-weight:300 900;src:url(data:font/ttf;base64,{b(R+"Figtree.ttf")})}}body{{margin:0;background:#000}}canvas{{display:block}}</style><canvas id="v" width="1080" height="1920"></canvas><script>
var IMG = {{}}, LOGO = "data:image/svg+xml;base64,{b(R+"logo-mark.svg")}";
{open('vlib.js',encoding='utf-8').read()}
{RIG}
{WH}{HW}{PO}{CO}{CR}{KZ}{extra}
{open(f'film{n}.js',encoding='utf-8').read()}
var cv = document.getElementById('v');
async function ready(){{ await Promise.all([document.fonts.load('90px Marcellus','Ağış'), document.fonts.load('500 40px Figtree','Ağış'), document.fonts.load('600 40px Figtree','Ağış')]); await new Promise(function(r){{ IMG.logo = new Image(); IMG.logo.onload = r; IMG.logo.src = LOGO; }}); if (window.prep) await prep(); }}
function shot(t, q){{ film(cv, SC, t); return cv.toDataURL('image/jpeg', q || .93); }}
</script>'''
open(f'film{n}.html','w',encoding='utf-8').write(html); print(n,len(html)//1024,'KB')
