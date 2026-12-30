# -*- coding: utf-8 -*-
"""TR <-> EN sayfa eşlemesi, dil seçici ve hreflang bağlantıları."""
SITE = "https://drihsaneren.com/"

# Türkçe dosya adı -> İngilizce dosya adı (en/ klasörü içinde)
EN = {
    "index.html": "index.html",
    "bilgi.html": "health-library.html",
    "stres.html": "stress.html",
    "yenilikler.html": "medical-advances.html",
    "bel-agrisi.html": "low-back-pain.html",
    "bel-fitigi.html": "lumbar-disc-herniation.html",
    "boyun-agrisi.html": "neck-pain.html",
    "boyun-fitigi.html": "cervical-disc-herniation.html",
    "diz-kireclenmesi.html": "knee-osteoarthritis.html",
    "donuk-omuz.html": "frozen-shoulder.html",
    "inme-rehabilitasyonu.html": "stroke-rehabilitation.html",
    "topuk-dikeni.html": "plantar-fasciitis.html",
    "omuz-sikismasi.html": "shoulder-impingement.html",
    "karpal-tunel-sendromu.html": "carpal-tunnel-syndrome.html",
    "dusme-onleme.html": "fall-prevention.html",
    "protez-sonrasi.html": "joint-replacement-rehab.html",
    "masa-basi.html": "desk-work.html",
    "kalca-kireclenmesi.html": "hip-osteoarthritis.html",
    "tenisci-dirsegi.html": "tennis-elbow.html",
    "kemik-erimesi.html": "osteoporosis.html",
    "ayak-bilegi-burkulmasi.html": "ankle-sprain.html",
    "recete.html": "exercise-plan.html",
    "sabah-rutini.html": "morning-routine.html",
    "hareket.html": "how-much-exercise.html",
    "uyku.html": "sleep.html",
    "parkinson.html": "parkinsons-disease.html",
    "kalca-kirigi.html": "hip-fracture-rehab.html",
    "kanser-egzersiz.html": "exercise-and-cancer.html",
    "menisku-yirtigi.html": "meniscus-tear.html",
    "fibromiyalji.html": "fibromyalgia.html",
    "bas-donmesi.html": "vertigo-bppv.html",
    "ankilozan-spondilit.html": "ankylosing-spondylitis.html",
    "diz-onu-agrisi.html": "anterior-knee-pain.html",
    "asil-tendinopatisi.html": "achilles-tendinopathy.html",
    "bas-agrisi.html": "headache.html",
    "skolyoz.html": "scoliosis.html",
    "rotator-manset-yirtigi.html": "rotator-cuff-tear.html",
    "cene-eklemi.html": "jaw-joint-tmd.html",
    "idrar-kacirma.html": "urinary-incontinence.html",
    "gebelikte-bel-agrisi.html": "pregnancy-back-pain.html",
    "dar-kanal.html": "lumbar-spinal-stenosis.html",
    "bel-kaymasi.html": "spondylolisthesis.html",
    "huzursuz-bacak.html": "restless-legs-syndrome.html",
    "kuyruk-sokumu-agrisi.html": "tailbone-pain.html",
    "bebeklerde-tortikolis.html": "torticollis-in-babies.html",
    "dis-sikma.html": "teeth-grinding-bruxism.html",
    "adim-hedefi.html": "step-goal-planner.html",
    "sakatlanmayi-onleyen-isinma.html": "injury-prevention-warm-up.html",
    "zayiflama-ilaci-ve-kas.html": "weight-loss-medication-and-muscle.html",
    "uzun-covid.html": "long-covid.html",
    "kosucu-dizi.html": "iliotibial-band-syndrome.html",
    "alti-dakika-yurume-testi.html": "six-minute-walk-test.html",
    "tansiyon-gunlugu.html": "blood-pressure-diary.html",
    "yuksek-tansiyon.html": "high-blood-pressure.html",
    "yogun-bakim-sonrasi.html": "recovery-after-intensive-care.html",
    "diyabette-egzersiz.html": "exercise-and-diabetes.html",
    "denge-antrenmani.html": "balance-training.html",
    "yemek-sonrasi-yuruyus.html": "walk-after-meals.html",
    "omurga-kirigi.html": "vertebral-fracture.html",
    "dupuytren-kontrakturu.html": "dupuytrens-contracture.html",
    "kalp-yetmezligi.html": "heart-failure.html",
    "iki-dakika-adim-testi.html": "two-minute-step-test.html",
    "guc-devresi.html": "home-strength-circuit.html",
    "pelvik-organ-sarkmasi.html": "pelvic-organ-prolapse.html",
    "beyin-sarsintisi.html": "concussion.html",
    "periferik-arter-hastaligi.html": "peripheral-arterial-disease.html",
    "besinci-metatars-kirigi.html": "fifth-metatarsal-fracture.html",
    "omuz-ucu-yaralanmasi.html": "ac-joint-injury.html",
    "cekic-parmak.html": "mallet-finger.html",
    "kasik-zorlanmasi.html": "groin-strain.html",
    "kaburga-kirigi.html": "broken-ribs.html",
    "bel-fitigi-ameliyati-sonrasi.html": "after-lumbar-disc-surgery.html",
    "buyume-agrilari.html": "growing-pains.html",
    "koprucuk-kemigi-kirigi.html": "broken-collarbone.html",
    "ayak-bilegi-kirigi.html": "ankle-fracture.html",
    "baldir-kasi-zorlanmasi.html": "calf-strain.html",
    "omuz-kireclenmesi.html": "shoulder-osteoarthritis.html",
    "asil-tendonu-kopmasi.html": "achilles-tendon-rupture.html",
    "kubital-tunel-sendromu.html": "cubital-tunnel-syndrome.html",
    "diz-kapagi-cikigi.html": "dislocated-kneecap.html",
    "sever-hastaligi.html": "severs-disease.html",
    "karin-kasi-ayrilmasi.html": "diastasis-recti.html",
    "omuzda-kirec-birikmesi.html": "calcific-tendinopathy.html",
    "boyun-incinmesi.html": "whiplash.html",
    "el-kireclenmesi.html": "hand-osteoarthritis.html",
    "eklem-hipermobilitesi.html": "joint-hypermobility.html",
    "el-bilegi-kirigi.html": "wrist-fracture.html",
    "morton-noromasi.html": "mortons-neuroma.html",
    "osgood-schlatter.html": "osgood-schlatter.html",
    "sakroiliak-eklem-agrisi.html": "sacroiliac-joint-pain.html",
    "arka-uyluk-zorlanmasi.html": "hamstring-injury.html",
    "kaval-kemigi-agrisi.html": "shin-splints.html",
    "boyun-tutulmasi.html": "wry-neck.html",
    "ganglion-kisti.html": "ganglion-cyst.html",
    "gece-bacak-kramplari.html": "night-leg-cramps.html",
    "kurek-kemigi-arasi-agri.html": "pain-between-shoulder-blades.html",
    "baker-kisti.html": "bakers-cyst.html",
    "kambur-durus.html": "kyphosis.html",
    "piriformis-sendromu.html": "piriformis-syndrome.html",
    "omuz-cikigi.html": "shoulder-dislocation.html",
    "atlet-dizi.html": "jumpers-knee.html",
    "kalca-sikismasi.html": "hip-impingement.html",
    "boyun-duzlesmesi.html": "straight-neck.html",
    "on-capraz-bag.html": "acl-injury.html",
    "romatoid-artrit.html": "rheumatoid-arthritis.html",
    "surekli-usume.html": "always-feeling-cold.html",
    "titreme.html": "tremor.html",
    "yuz-felci.html": "bells-palsy.html",
    "kalca-yan-agrisi.html": "lateral-hip-pain.html",
    "lenfodem.html": "lymphoedema.html",
    "de-quervain.html": "de-quervains-tenosynovitis.html",
    "diyabetik-noropati.html": "diabetic-neuropathy.html",
    "duztabanlik.html": "flat-feet.html",
    "halluks-valgus.html": "bunions.html",
    "tetik-parmak.html": "trigger-finger.html",
    "golfcu-dirsegi.html": "golfers-elbow.html",
    "guillain-barre.html": "guillain-barre-syndrome.html",
    "sarkopeni.html": "sarcopenia.html",
    "demans-egzersiz.html": "dementia-and-exercise.html",
    "dizin-12-sirri.html": "knee-12-secrets.html",
    "uc-kapi.html": "three-doors.html",
    "ortez-protez.html": "orthoses-prostheses.html",
    "kisiye-ozel-tabanlik.html": "custom-insoles.html",
    "kinetik-zincir.html": "kinetic-chain.html",
    "core-bolgesi.html": "core-stability.html",
    "postur.html": "posture.html",
    "yuruyus-analizi.html": "gait-analysis.html",
    "hastayi-yurutmek.html": "helping-someone-walk.html",
    "yurumek-neden-onemli.html": "why-walking-matters.html",
    "yuruyus-fazlari.html": "gait-phases.html",
    "baston-yurutec-ayari.html": "cane-walker-height.html",
    "kol-bukme-testi.html": "arm-curl-test.html",
    "ampute-rehabilitasyonu.html": "lower-limb-amputation-rehabilitation.html",
    "diz-bursiti.html": "prepatellar-bursitis.html",
    "polimiyalji-romatika.html": "polymyalgia-rheumatica.html",
    "haftalik-hareket-plani.html": "weekly-activity-planner.html",
    "ayak-bilegi-esneklik-testi.html": "ankle-mobility-test.html",
    "bobrek-hastaligi-egzersiz.html": "kidney-disease-exercise.html",
    "dusuk-el.html": "wrist-drop.html",
    "gut-hastaligi.html": "gout.html",
    "ev-guvenligi.html": "home-safety-checklist.html",
    "topuk-kaldirma-testi.html": "heel-raise-test.html",
    "dusuk-ayak.html": "foot-drop.html",
    "ayak-basparmagi-kireclenmesi.html": "hallux-rigidus.html",
    "boyunda-omurilik-basisi.html": "degenerative-cervical-myelopathy.html",
    "konusma-testi.html": "talk-test.html",
    "kompleks-bolgesel-agri-sendromu.html": "complex-regional-pain-syndrome.html",
    "uylukta-uyusma.html": "meralgia-paraesthetica.html",
    "robotik-rehabilitasyon.html": "robotic-rehabilitation.html",
    "uzun-yolculuk.html": "long-journeys.html",
    "astim-egzersiz.html": "asthma-exercise.html",
    "dirsek-bursiti.html": "elbow-bursitis.html",
    "tarsal-tunel-sendromu.html": "tarsal-tunnel-syndrome.html",
    "torasik-cikis-sendromu.html": "thoracic-outlet-syndrome.html",
    "kisin-hareket.html": "moving-safely-in-winter.html",
    "miyofasiyal-agri.html": "myofascial-pain.html",
    "stres-boyun-bel.html": "stress-neck-and-back-pain.html",
    "gorunmez-canta.html": "invisible-backpack.html",
    "oturma-suresi.html": "sitting-time-calculator.html",
    "dustukten-sonra-kalkma.html": "getting-up-after-a-fall.html",
    "tempolu-yuruyus.html": "brisk-walking-metronome.html",
    "pelvik-taban-zamanlayicisi.html": "pelvic-floor-timer.html",
    "dusme-riski-testi.html": "fall-risk-check.html",
    "dort-asamali-denge-testi.html": "4-stage-balance-test.html",
    "mola-zamanlayicisi.html": "desk-break-timer.html",
    "kalk-yuru-testi.html": "timed-up-and-go.html",
    "bel-boy-orani.html": "waist-to-height-ratio.html",
    "nabiz-olcer.html": "pulse-check.html",
    "agri-gunlugu.html": "pain-diary.html",
    "yurume-hizi-testi.html": "gait-speed-test.html",
    "sandalye-testi.html": "chair-stand-test.html",
    "egzersizde-agri.html": "pain-during-exercise.html",
    "agriyi-anlamak.html": "understanding-pain.html",
    "hareket-atistirmaliklari.html": "exercise-snacks.html",
    "denge-testi.html": "balance-test.html",
    "kucuk-adimlar.html": "small-steps-planner.html",
    "kas-gevsetme.html": "progressive-muscle-relaxation.html",
    "ruh-hali-olcumu.html": "mood-check.html",
    "ruh-sagligi-egzersiz.html": "exercise-for-mental-health.html",
    "omurilik-yaralanmasi.html": "spinal-cord-injury.html",
    "koah.html": "copd-pulmonary-rehabilitation.html",
    "kalp-rehabilitasyonu.html": "cardiac-rehabilitation.html",
    "multipl-skleroz.html": "multiple-sclerosis.html",
    "otur-kalk-testi.html": "sitting-rising-test.html",
    "duvar-oturusu.html": "wall-sit-blood-pressure.html",
    "ic-cekis.html": "cyclic-sighing.html",
    "doga-recetesi.html": "nature-prescription.html",
    "bag-kurmak.html": "social-connection.html",
    "dost-molasi.html": "self-kindness-break.html",
    "nobel-2026.html": "nobel-prizes-2026.html",
}
TR = {v: k for k, v in EN.items()}


def tr_url(fname):
    return SITE if fname == "index.html" else SITE + fname


def en_url(fname):
    e = EN[fname]
    return SITE + "en/" if e == "index.html" else SITE + "en/" + e


def hreflang(fname):
    """Aynı bloğu hem TR hem EN sayfanın <head>'ine koyarız."""
    return (f'<link rel="alternate" hreflang="tr" href="{tr_url(fname)}">\n'
            f'<link rel="alternate" hreflang="en" href="{en_url(fname)}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{tr_url(fname)}">\n')


LANG_CSS = """
  .lang{display:inline-flex;align-items:center;flex:none;gap:2px;padding:2px;border:1px solid var(--line-strong);border-radius:999px;font-size:12px;font-weight:600;letter-spacing:.08em;line-height:1}
  .lang a{display:block;padding:6px 9px;border-radius:999px;color:var(--ink-soft);text-decoration:none}
  .lang a:hover{color:var(--foil)}
  .lang a[aria-current]{background:var(--foil);color:var(--ground)}
  .bar .lang{margin-left:auto}
  .links + .lang{margin-left:0}
  .bar .lang + .cta{margin-left:0}
  @media (max-width:900px){.links + .lang{margin-left:auto}}
  .bar .cta,.links a{white-space:nowrap}
  @media (min-width:901px) and (max-width:1099px){.links a.opt{display:none}}
  @media (max-width:480px){.bar .wrap{gap:10px}.brand{font-size:16px;gap:8px}.bar .cta{padding:8px 11px;font-size:13.5px}
    .lang{padding:0;border:0;gap:0;font-size:11px}.lang a[aria-current]{display:none}
    .lang a{display:grid;place-items:center;width:31px;height:31px;box-sizing:border-box;padding:0;border:1px solid var(--line-strong)}
    .lang a:hover{border-color:var(--foil)}}
  @media (max-width:350px){.brand{font-size:0;gap:0}}
"""


def switcher(fname, lang="tr"):
    """TR sayfada: TR etkin, EN -> en/<slug>. EN sayfada: EN etkin, TR -> ../<dosya>."""
    if lang == "tr":
        tr_href = fname
        en_href = "en/" if fname == "index.html" else "en/" + EN[fname]
        return (f'<div class="lang" role="group" aria-label="Dil seçimi">'
                f'<a href="{tr_href}" lang="tr" hreflang="tr" aria-label="Türkçe" aria-current="true">TR</a>'
                f'<a href="{en_href}" lang="en" hreflang="en" aria-label="English">EN</a></div>')
    tr_href = "../" if fname == "index.html" else "../" + fname
    en_href = EN[fname]
    return (f'<div class="lang" role="group" aria-label="Language">'
            f'<a href="{tr_href}" lang="tr" hreflang="tr" aria-label="Türkçe">TR</a>'
            f'<a href="{en_href}" lang="en" hreflang="en" aria-label="English" aria-current="true">EN</a></div>')
