# -*- coding: utf-8 -*-
# Kart, hap, sekme ve kategori metinlerinin İngilizceleri; en son yp_dump() çalışır.
for _a, _b in [
 ("Yürüyüş", "Walking"), ("Postür ve core", "Posture and core"), ("Ortez ve protez", "Orthoses and prostheses"),
 ("Bir adımın sekiz fazı", "The eight phases of a step"), ("Figürü yürütün, durdurun, içine bakın: hangi anda hangi kas çalışır, ağırlık merkezi nasıl ilerler?", "Walk the figure, stop it and look inside: which muscle works when, and how does the centre of mass travel?"), ("Yürüyüşün fazları", "Phases of walking"),
 ("Yürümek vücutta neyi değiştirir?", "What does walking change in your body?"), ("Kalpten bağırsağa, beyinden lenfe on uzmanlık alanı ve her birinin arkasındaki araştırma.", "Ten specialties, from heart to bowel and brain to lymph, and the research behind each."), ("Yürümenin faydaları", "Benefits of walking"),
 ("Bir hastayı nasıl yürütürüz?", "How do we help someone walk?"), ("Korse, yürüteç, baston: hepsi bir destek. Denge laboratuvarında açıp kapatın, farkı görün.", "Brace, walker, cane: each is a support. Switch them on and off in the balance laboratory and see the difference."), ("Hastayı yürütmek", "Helping someone walk"),
 ("Kişiye özel yürüyüş analizi", "Personal gait analysis"), ("Nedir, nasıl yapılır, beş çeşidi neyi ölçer? Kanıt nerede güçlü, nerede satış cümlesi?", "What is it, how is it done and what do its five types measure? Where is the evidence strong, and where is it a sales pitch?"), ("Yürüyüş analizi", "Gait analysis"),
 ("Duruş atölyesi", "The posture workshop"), ("Baş, sırt ve bel ayarlarıyla oynayın, yükün nereye kaydığını görün. Duruşu güçlendiren altı hareket.", "Adjust the head, back and lower back and see where the load goes. Six exercises for posture."),
 ("Core bölgesi: gövdenin çekirdeği", "The core: kernel of the trunk"), ("Core nedir, kelime nereden gelir, kolunuz kalkmadan önce bedeniniz neye hazırlanır? Egzersizleriyle.", "What is the core, where does the word come from, and what does your body prepare for before the arm moves? With exercises."), ("Core bölgesi", "The core"),
 ("Kinetik zincir ve egzersiz türleri", "The kinetic chain and types of exercise"), ("Açık ve kapalı zincir, fonksiyonel egzersiz, aerobik, kalistenik: ne demek, ne işe yarar?", "Open and closed chain, functional exercise, aerobic, calisthenics: what do they mean and what are they for?"), ("Kinetik zincir", "Kinetic chain"),
 ("Destek atlası: ortez ve protez", "The support atlas: orthoses and prostheses"), ("Boyunluktan yürüme cihazına, korseden proteze: ne işe yarar, ne zaman gerekir, nelere dikkat edilir?", "From collars to walking braces, from corsets to prostheses: what they do, when they are needed and what to watch for."), ("Ortez ve protez atlası", "Orthosis and prosthesis atlas"),
 ("Kişiye özel tabanlık", "Custom insoles"), ("Kime gerçekten yarar, hazır tabanlıktan farkı var mı, nasıl yapılır? Basınç haritasında deneyin.", "Who really benefits, are they different from ready-made ones and how are they made? Try it on the pressure map."),
 ("Adımın içini gösteren canlandırmalar, yürümenin vücuda etkisi, bir hastayı güvenle yürütmek ve kişiye özel analiz.", "Animations that show the inside of a step, what walking does to the body, helping someone walk safely and personal gait analysis."), ("Yürüyüşle ilgili testler ve araçlar", "Tests and tools for walking"),
 ("Duruş, gövdenin çekirdeği ve gücün yerden ele yolculuğu: ne demek, neye yarar, evde nasıl çalışılır?", "Posture, the core and the journey of power from ground to hand: what they mean, what they are for and how to train them at home."), ("Duruşla ilgili rehberler", "Guides on posture"),
 ("Korseden proteze 53 desteğin özgün çizimli atlası, kişiye özel tabanlık ve güvenilir yeri tanımanın yolları. Marka adı yok.", "An atlas of 53 supports in original drawings, from braces to prostheses, custom insoles and how to recognise a trustworthy place. No brand names."), ("Desteklerin geçtiği rehberler", "Guides that mention supports"),
 ("Hastalıklar", "Conditions"), ("Rehabilitasyon", "Rehabilitation"), ("Postür, core", "Posture, core"), ("Ortez, protez", "Orthoses"), ("Bilim", "Science"),
 ("Son güncelleme: 30 Aralık 2026", "Last updated: 30 December 2026"),
]: T(_a, _b)
# Kapanış kartı cümleleri, WhatsApp iletileri ve T() ile sarılmamış birimler
def _cta(tr, en, wtr, wen):
    T(tr + " için ev ortamında kapsamlı fonksiyonel değerlendirme ve kişiye özel rehabilitasyon seansı planlamak isterseniz WhatsApp'tan iletişime geçebilirsiniz.", "If you would like to plan a comprehensive functional assessment at home and a personalised rehabilitation session for " + en + ", you can get in touch on WhatsApp.")
    YP_WA["Merhaba, " + wtr + " için evde değerlendirme ve seans planlamak istiyorum."] = "Hello, I would like to book a home assessment and session for " + wen + "."
_cta("Yürüyüş değerlendirmesi ve yürüme eğitimi", "walking assessment and training", "yürüyüş değerlendirmesi", "a walking assessment")
_cta("Yürüyüş programı ve kondisyon", "a walking programme and fitness", "yürüyüş programı", "a walking programme")
_cta("Evde yürüme eğitimi ve doğru destek seçimi", "walking training at home and choosing the right support", "evde yürüme eğitimi", "walking training at home")
_cta("Kişiye özel yürüyüş değerlendirmesi", "a personal walking assessment", "yürüyüş analizi", "gait analysis")
_cta("Duruş değerlendirmesi ve kişiye özel egzersiz", "a posture assessment and personalised exercise", "duruş değerlendirmesi", "a posture assessment")
_cta("Gövde kontrolü ve kişiye özel core egzersizi", "trunk control and personalised core exercise", "core egzersizi", "core exercise")
_cta("Kişiye özel egzersiz programı", "a personalised exercise programme", "kişiye özel egzersiz programı", "a personalised exercise programme")
_cta("Ayak ağrısı ve yürüyüş değerlendirmesi", "foot pain and a walking assessment", "ayak ağrısı ve yürüyüş değerlendirmesi", "foot pain and a walking assessment")
_cta("Ortez ya da protezle evde yürüme ve egzersiz çalışması", "walking and exercise at home with an orthosis or prosthesis", "ortez ya da protez kullanımı", "using an orthosis or prosthesis")
for _a, _b, _c in [("İlk temas", "Initial contact", "0–2"), ("Yüklenme", "Loading response", "2–12"), ("Orta duruş", "Mid stance", "12–31"), ("Son duruş", "Terminal stance", "31–50"), ("Salınıma hazırlık", "Pre-swing", "50–62"), ("İlk salınım", "Initial swing", "62–75"), ("Orta salınım", "Mid swing", "75–87"), ("Son salınım", "Terminal swing", "87–100")]:
    T(f"{_a}<small>%{_c}</small>", f"{_b}<small>{_c}%</small>")
T("5 cm", "5 cm"); T("+44 m", "+44 m")
for _a, _b in [("Gövde dikliği", "Upright trunk"), ("Yerdeki destek alanı", "Base of support"), ("Kolların paylaştığı yük", "Load shared by the arms")]:
    for _i in range(3): T(f'{_a}<i><b data-m="{_i}"></b></i>', f'{_b}<i><b data-m="{_i}"></b></i>')
T("cor<small>Latince: kalp</small>", "cor<small>Latin: heart</small>"); T("cœur<small>Fransızca: kalp</small>", "cœur<small>French: heart</small>"); T("core<small>İngilizce: çekirdek, öz</small>", "core<small>English: kernel, centre</small>")
T('Yürürken ikisi sırayla yaşanır: yere basan bacak kapalı, havadaki bacak açık zincirdir. <a href="yuruyus-fazlari.html">Yürüyüş laboratuvarında görün →</a>', 'Walking uses both in turn: the leg on the ground is a closed chain, the leg in the air an open one. <a href="yuruyus-fazlari.html">See it in the walking laboratory →</a>')
for _k in [_x for _x in list(YP_PAIRS) if _x.startswith("Yaşlı bir hastayı yürütürken uygun kişide")]:
    T(_k + " " + OBS_TAIL, YP_PAIRS[_k] + " I share this as my own observation, not as a research finding; not everyone may respond in the same way.")
for _s in (GF_SRC, WH_SRC, HW_SRC, GA_SRC, PO_SRC, CO_SRC, KZ_SRC, OP_SRC, TB_SRC):   # kaynakçalar zaten İngilizce
    for _x in _s: YP_PAIRS.setdefault(_x, _x)
for _a, _b, _c, _d in [("1. Derin karın kası", "vincin ayakları açılır", "1. Deep abdominal muscle", "the crane’s feet go down"), ("2. Omuz kası", "piston güç verir", "2. Shoulder muscle", "the piston powers up"), ("3. Kol hareket eder", "yük kalkar", "3. The arm moves", "the load rises")]:
    T(f"{_a}<small>{_b}</small>", f"{_c}<small>{_d}</small>")
for _a, _b, _m, _w in [("Rakete ulaşan güç", "Power that reaches the racket", "p", 92), ("Omuz ve dirseğe binen yük", "Load on the shoulder and elbow", "l", 34)]:
    T(f'{_a}<i><b data-m="{_m}" style="width:{_w}%"></b></i>', f'{_b}<i><b data-m="{_m}" style="width:{_w}%"></b></i>')
for _k, _v in list(WH_LIT.items()): T("<b>Işıklanan yerler:</b>" + _v, "<b>Lit up:</b>" + YP_PAIRS[_v])
yp_dump()
