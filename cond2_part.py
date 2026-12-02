# -*- coding: utf-8 -*-
# Yeni hastalık rehberleri: menisküs yırtığı, fibromiyalji, baş dönmesi (BPPV), ankilozan spondilit.
# rehab_part.py'den sonra exec edilir.

def _ex2(key, base, title, text, dose):
    SV[key] = SV[base]
    EXT[key] = (title, text, dose)

MOTION = '<path d="M20 42 H32 M16 54 H30 M20 66 H32" stroke="#B9CBC6" stroke-width="2.5" stroke-linecap="round"/>'
W_A = "M59 40 L50 56 L46 70"
W_B = "M59 40 L68 54 L76 64"
L_A = "M58 72 L70 92 L76 112"
L_B = "M58 72 L50 92 L42 112"
SV["walk"] = fig(GRD + MOTION +
    f'<path class="fig" d="{W_B}">{anim_d(f"{W_B};{W_A};{W_B}", dur="1.6s")}</path>'
    f'<path class="fig" d="{L_B}">{anim_d(f"{L_B};{L_A};{L_B}", dur="1.6s")}</path>'
    '<path class="fig" d="M60 32 L58 72"/>'
    f'<path class="fig hl" d="{L_A}">{anim_d(f"{L_A};{L_B};{L_A}", dur="1.6s")}</path>'
    f'<path class="fig" d="{W_A}">{anim_d(f"{W_A};{W_B};{W_A}", dur="1.6s")}</path>'
    '<circle class="hd" cx="61" cy="22" r="8"/><path d="M68 20 L73 23 L68 25 Z" fill="#2A6F6B"/>',
    "Tempolu yürüyüş")

WALL_L = '<path class="obj" d="M34 8 V112" stroke-width="5"/>'
SP_A, SP_B = "M42 76 Q52 58 48 40", "M42 76 Q41 58 42 40"
AR_A, AR_B = "M48 44 L56 60 L58 74", "M42 44 L48 60 L50 74"
SV["wallpost"] = fig(GRD + WALL_L +
    '<path class="fig" d="M42 76 L42 112 M42 76 L48 112"/>'
    f'<path class="fig hl" d="{SP_A}">{anim_d(f"{SP_A};{SP_B};{SP_A}", dur="4s")}</path>'
    f'<path class="fig" d="{AR_A}">{anim_d(f"{AR_A};{AR_B};{AR_A}", dur="4s")}</path>'
    f'<g>{anim_t("0 0;-8 -2;0 0", dur="4s")}<circle class="hd" cx="50" cy="30" r="8"/><path d="M57 28 L62 31 L57 33 Z" fill="#2A6F6B"/></g>'
    '<path d="M80 34 H66 M70 30 L66 34 L70 38" stroke="#C8963E" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
    "Duvara yaslanarak dik duruş")

# ---- Epley manevrası (sağ kulak) ------------------------------------------------
BED = '<path class="obj" d="M8 88 H112 M12 88 V112 M108 88 V112"/>'
BED_S = '<path class="obj" d="M8 88 H80 M12 88 V112 M76 88 V112"/>'
PILLOW = '<rect x="24" y="79" width="22" height="9" rx="4" fill="#B9CBC6"/>'


def head_inset(a0, a1, label):
    """Sağ üstte yukarıdan görülen baş: burun yönü başın dönüş açısını gösterir (saat yönü = sağa)."""
    anim = ""
    if a0 != a1:
        anim = (f'<animateTransform attributeName="transform" type="rotate" values="{a0} 98 22;{a1} 98 22;{a1} 98 22" '
                'keyTimes="0;0.4;1" dur="4s" repeatCount="indefinite" calcMode="spline" keySplines="0.45 0 0.55 1;0 0 1 1"/>')
    return ('<circle cx="98" cy="22" r="15" fill="#ffffff" fill-opacity=".5" stroke="#B9CBC6" stroke-width="1.5"/>'
            '<path d="M98 8 V36" stroke="#B9CBC6" stroke-width="1.5" stroke-dasharray="2 3"/>'
            f'<g transform="rotate({a1} 98 22)">{anim}<circle class="hd" cx="98" cy="22" r="7"/>'
            '<path d="M94.5 16 L98 9.5 L101.5 16 Z" fill="#C8963E"/></g>'
            f'<text x="98" y="49" text-anchor="middle" font-size="10" font-weight="600" fill="#C8963E" '
            f'font-family="Figtree,system-ui,sans-serif">{label}</text>')


LYING = ('<path class="fig" d="M60 84 H102 M60 84 L34 77 M38 78 L52 84"/>'
         '<path class="fig" d="M34 77 L25 81"/><circle class="hd" cx="18" cy="82" r="7"/>')

SV["ep1"] = fig(GRD + BED + PILLOW +
    '<path class="fig" d="M60 84 H102 M60 84 L58 54 M58 58 L66 72 L72 82"/>'
    '<circle class="hd" cx="58" cy="45" r="8"/><path d="M65 43 L70 46 L65 48 Z" fill="#2A6F6B"/>'
    + head_inset(0, 45, "45°"), "Başı sağa çevirme")

SV["ep2"] = fig(GRD + BED + PILLOW +
    '<path class="fig" d="M60 84 H102"/>'
    '<g transform="rotate(0 60 84)"><animateTransform attributeName="transform" type="rotate" '
    'values="90 60 84;0 60 84;0 60 84" keyTimes="0;0.3;1" dur="4.5s" repeatCount="indefinite" '
    'calcMode="spline" keySplines="0.45 0 0.55 1;0 0 1 1"/>'
    '<path class="fig hl" d="M60 84 L34 77"/><path class="fig" d="M38 78 L52 84 M34 77 L25 81"/>'
    '<circle class="hd" cx="18" cy="82" r="7"/></g>'
    + head_inset(45, 45, "45°"), "Sırtüstü uzanma")

SV["ep3"] = fig(GRD + BED + PILLOW + LYING +
    '<path d="M6 66 A14 14 0 0 1 30 66 M26 61 L30 66 L24 68" stroke="#C8963E" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    + head_inset(45, -45, "90°"), "Başı sola çevirme")

SV["ep4"] = fig(GRD + BED + PILLOW +
    '<path class="fig" d="M60 84 L80 77 L100 84 M60 84 L34 77 M34 77 L25 81"/>'
    '<path class="fig hl" d="M40 76 L52 70 L60 76"/><circle class="hd" cx="18" cy="82" r="7"/>'
    '<path d="M36 60 Q58 44 80 58 M74 52 L80 58 L72 60" stroke="#C8963E" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    + head_inset(-45, -135, "90°"), "Sol yana dönme")

SV["ep5"] = fig(GRD + BED_S + PILLOW +
    '<path class="fig" d="M70 84 L86 86 L88 112 M70 84 L66 54 M66 58 L58 72 L54 84"/>'
    '<circle class="hd" cx="65" cy="45" r="8"/><path d="M72 43 L77 46 L72 48 Z" fill="#2A6F6B"/>'
    '<path d="M44 76 V54 M39 59 L44 54 L49 59" stroke="#C8963E" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round">'
    '<animate attributeName="opacity" values="0.2;1;0.2" dur="2s" repeatCount="indefinite"/></path>',
    "Sol taraftan oturma")

EXT.update({
 "walk": ("Tempolu yürüyüş", "Rahat ayakkabılarla, konuşabileceğiniz ama şarkı söyleyemeyeceğiniz bir tempoda yürüyün. Kötü günlerde süreyi kısaltın ama tamamen bırakmayın.", "5–10 dakikayla başlayın; her hafta birkaç dakika artırın"),
 "wallpost": ("Duvara yaslanarak dik duruş", "Sırtınızı duvara verin; topuklarınız, kalçanız ve kürek kemikleriniz duvara değsin. Çenenizi hafifçe içeri çekerek başınızın arkasını duvara yaklaştırın, 5 saniye tutun. Başınızın duvara ne kadar yaklaştığını zaman zaman kontrol etmek duruşunuzu izlemenize yardım eder.", "10 tekrar, her gün"),
 "ep1": ("1. Başınızı sağa çevirin", "Yatağın üzerinde, bacaklarınız önde uzanmış olarak oturun. Arkanızda, uzandığınızda omuzlarınızın altına gelecek bir yastık olsun. Başınızı 45 derece sağa çevirin.", "Başlangıç pozisyonu"),
 "ep2": ("2. Hızla sırtüstü uzanın", "Başınız sağa dönük kalacak şekilde hızla sırtüstü uzanın. Omuzlarınız yastıkta, başınız hafifçe geriye düşmüş ve yatağa değiyor olsun. Baş dönmesi olabilir; geçmesini bekleyin.", "En az 30 saniye, baş dönmesi geçene kadar"),
 "ep3": ("3. Başınızı sola çevirin", "Başınızı kaldırmadan 90 derece sola çevirin. Artık 45 derece sola bakıyor olacaksınız.", "En az 30 saniye"),
 "ep4": ("4. Sol yanınıza dönün", "Başınızla birlikte gövdenizi de 90 derece sola, yatağın içine doğru çevirin. Yüzünüz aşağıya, yatağa doğru bakacak.", "En az 30 saniye"),
 "ep5": ("5. Sol taraftan oturun", "Yavaşça sol tarafınızdan yatağın kenarına oturun. Birkaç dakika oturarak bekleyin, hemen ayağa kalkmayın.", "Günde 3 kez, 24 saat baş dönmesi olmayana kadar"),
})
_ex2("ep6", "tandem", "Denge egzersizi", "Baş dönmesi geçtikten sonra da bir süre dengesizlik hissi kalabilir. Tezgâha hafifçe tutunarak bir ayağınızı diğerinin tam önüne koyun ve dengede durun. Kolaylaştıkça tutunmayı azaltın.", "30 saniye, 3 kez")

# ============================================================== MENİSKÜS YIRTIĞI
_ex2("mn_quad", "quad", "Havluya bastırma", "Sırtüstü uzanın, dizinizin altına rulo yapılmış bir havlu koyun. Dizinizin arkasını havluya bastırarak uyluğunuzun ön kasını sıkın, 5 saniye tutun ve gevşeyin. Ağrılı dönemde de yapılabilir.", "10 tekrar, günde 3 kez")
_ex2("mn_slr", "slr", "Düz bacak kaldırma", "Sırtüstü uzanın, diğer dizinizi bükün. Uyluğunuzu sıkıp dizinizi düz tutarak bacağınızı diğer dizinizin hizasına kadar kaldırın, 2–3 saniye bekleyip yavaşça indirin.", "10 tekrar, 2–3 set")
_ex2("mn_kext", "kext", "Oturarak diz açma", "Sandalyeye dik oturun. Dizinizi yavaşça düzeltip uyluğunuzun ön kasını sıkın, 3 saniye tutun ve yavaşça indirin. Kolaylaştıkça ayak bileğinize hafif bir ağırlık ekleyebilirsiniz.", "10 tekrar, 2–3 set")
_ex2("mn_bridge", "bridge", "Köprü", "Sırtüstü yatın, dizleriniz bükülü, ayaklarınız yerde. Kalçanızı sıkarak yavaşça kaldırın, 2–3 saniye bekleyip indirin.", "10 tekrar, 2 set")
_ex2("mn_wall", "wall", "Duvarda yarım çömelme", "Sırtınızı duvara dayayın, ayaklarınız duvardan bir adım önde olsun. Dizlerinizi en fazla yarım çömelme kadar bükerek sırtınızı aşağı kaydırın, birkaç saniye bekleyip yukarı çıkın. Ağrı artıyorsa daha az bükün.", "8–10 tekrar, 2 set")
_ex2("mn_sls", "sls", "Tek ayak üzerinde denge", "Mutfak tezgâhına hafifçe tutunarak tek ayağınızın üzerinde durun, dizinizi hafifçe bükülü tutun. Kolaylaştıkça tutunmayı azaltın.", "30 saniye, her bacakta 3 kez")
SV["mn_kext"] = SV["kext"].replace("<figcaption>Oturarak diz düzeltme</figcaption>", "<figcaption>Oturarak diz açma</figcaption>")
SV["mn_sls"] = SV["sls"].replace("<figcaption>Tek ayak üzerinde durma</figcaption>", "<figcaption>Tek ayak üzerinde denge</figcaption>")

MN_FAQ = [
 ("MR'ımda menisküs yırtığı çıktı, ameliyat olmam gerekiyor mu?", "Çoğu zaman hayır. 50 yaşın üzerinde MR'da menisküs yırtığı çok sık görülür; yırtığı olanların yarısından fazlası son bir ayda hiç ağrı, sızı ya da tutukluk yaşamamıştı. Yıpranmaya bağlı yırtıklarda egzersiz tedavisi, çalışmalarda ameliyat kadar etkili bulundu. Karar MR görüntüsüne göre değil, şikâyetlerinize ve muayeneye göre verilir."),
 ("Fizyoterapi seansı mı, evde egzersiz mi?", "Menisküs yırtığı ve diz kireçlenmesi olan 879 kişiyle yapılan TeMPO çalışmasında, evde video ve broşürle yapılan egzersiz programına fizyoterapi seansları eklemek 3. ayda ağrıda anlamlı ek fark yaratmadı; 6. ve 12. ayda ise seans alan gruplarda (sahte uygulama yapılan grup dahil) ağrı biraz daha fazla azaldı. Yani evde düzenli egzersiz tek başına da değerli; seanslar programın doğru kurulmasına ve ilerletilmesine yardımcı olabilir."),
 ("MR çektirmem gerekiyor mu?", "Çoğu zaman ilk basamakta gerekmez. Avrupa'dan 84 cerrah ve bilim insanının hazırladığı ESSKA uzlaşı raporu, yıpranmaya bağlı yırtık şüphesinde MR'ı ilk incelemede önermiyor; diz röntgeni ise kireçlenme tanısını desteklemek ya da nadir başka sorunları görmek için yararlı. MR'da yırtık görülmesi, ağrının nedeninin o yırtık olduğunu da göstermez: 50 yaş üstünde MR'da yırtık görülenlerin %61'inde son bir ayda hiç diz şikâyeti yoktu. Ani bir yaralanma ya da kilitlenen diz gibi durumlarda hekiminiz farklı karar verebilir."),
 ("Ameliyat gerçekten işe yaramıyor mu?", "Yıpranmaya bağlı yırtıklarda çalışmalar ameliyatın egzersize üstün olmadığını gösteriyor. Finlandiya'da 35–65 yaş arası 146 kişiyle yapılan FIDELITY çalışmasında artroskopik menisküs kesimi sahte (plasebo) ameliyatla karşılaştırıldı; 1 yılın sonunda iki grupta da şikâyetler benzer şekilde azaldı. ESSKA uzlaşı raporu da bu ameliyatı ilk tedavi olarak önermiyor; en az 3 ay sonra ağrı ya da takılma gibi belirtiler sürüyorsa düşünülebileceğini, belirgin takılma ya da kilitlenme belirtileri olanlarda daha erken önerilebileceğini belirtiyor. Bu çalışmalar ani yaralanmayla oluşan yırtıkları kapsamıyor; bu yırtıklar ve kilitlenen diz ortopedi uzmanınca ayrıca değerlendirilir."),
 ("Menisküs kendiliğinden iyileşir mi?", "Menisküsün yalnızca dış kenarı kanlanır; bu bölgedeki küçük yırtıklar iyileşebilir, iç kısımdaki yırtıklar ise genellikle kendiliğinden kaynamaz. Ancak yırtık yerinde kalsa bile ağrı ve işlev çoğu zaman egzersizle belirgin şekilde düzelebilir."),
 ("Dizim takılıyor ya da kilitleniyor, ne yapmalıyım?", "Kısa süreli takılma hissi sık görülür ve çoğu zaman egzersizle azalır. Dizin bir konumda takılıp kalması ve düzeltilememesi ise yırtık bir parçanın eklemin arasına sıkışmasına bağlı olabilir. Bu durumda aynı gün bir ortopedi uzmanına ya da acil servise başvurun."),
 ("Koşabilir, spor yapabilir miyim?", "Ağrı ve şişlik kontrol altına alınıp uyluk kas gücü diğer bacağa yaklaştığında sporlara kademeli olarak dönülebilir. Önce yürüyüş, bisiklet ve yüzme gibi düşük yüklü aktivitelerle başlayın; zıplama ve ani dönüş gerektiren sporları en sona bırakın."),
]

MN_SRC = [
 "Beaufils P, Becker R, Kopf S, Englund M, Verdonk R, Ollivier M, Seil R. " + ext("https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5331096/", "Surgical management of degenerative meniscus lesions: the 2016 ESSKA meniscus consensus") + ". Knee Surg Sports Traumatol Arthrosc. 2017;25(2):335-346.",
 "Logerstedt DS, Scalzitti DA, Bennell KL, et al. " + ext("https://www.orthopt.org/uploads/content_files/files/Knee%20pain%20and%20mobility%20impairments%202018.pdf", "Knee pain and mobility impairments: meniscal and articular cartilage lesions revision 2018") + ". J Orthop Sports Phys Ther. 2018;48(2):A1-A50.",
 "Sihvonen R, et al. " + ext("https://doi.org/10.1056/NEJMoa1305189", "Arthroscopic partial meniscectomy versus sham surgery for a degenerative meniscal tear") + ". N Engl J Med. 2013;369:2515-2524. Özet: " + ext("https://www.helsinki.fi/en/news/health/finnish-research-revolutionise-indications-knee-surgery", "Helsinki Üniversitesi") + ".",
 "Fairbank TJ. " + ext("https://boneandjoint.org.uk/Article/10.1302/0301-620X.30B4.664", "Knee joint changes after meniscectomy") + ". J Bone Joint Surg Br. 1948;30B(4):664-670.",
 "Englund M, Guermazi A, Gale D, et al. " + ext("https://www.nejm.org/doi/full/10.1056/NEJMoa0800777", "Incidental meniscal findings on knee MRI in middle-aged and elderly persons") + ". N Engl J Med. 2008;359(11):1108-1115.",
 "Kise NJ, Risberg MA, Stensrud S, et al. " + ext("https://doi.org/10.1136/bmj.i3740", "Exercise therapy versus arthroscopic partial meniscectomy for degenerative meniscal tear in middle aged patients: randomised controlled trial with two year follow-up") + ". BMJ. 2016;354:i3740.",
 "van de Graaf VA, Noorduyn JCA, Willigenburg NW, et al. " + ext("https://pubmed.ncbi.nlm.nih.gov/30285177/", "Effect of early surgery vs physical therapy on knee function among patients with nonobstructive meniscal tears: the ESCAPE randomized clinical trial") + ". JAMA. 2018;320(13):1328-1337.",
 "Noorduyn JCA, van de Graaf VA, Willigenburg NW, et al. " + ext("https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2794027", "Effect of physical therapy vs arthroscopic partial meniscectomy in people with degenerative meniscal tears: five-year follow-up of the ESCAPE randomized clinical trial") + ". JAMA Netw Open. 2022.",
 "Siemieniuk RAC, Harris IA, Agoritsas T, et al. " + ext("https://www.bmj.com/content/357/bmj.j1982", "Arthroscopic surgery for degenerative knee arthritis and meniscal tears: a clinical practice guideline") + ". BMJ. 2017;357:j1982.",
 "Katz JN, et al. A randomized trial of physical therapy for meniscal tear and knee pain. N Engl J Med. 2025. doi:10.1056/NEJMoa2503385. Özet: " + ext("https://news.massgeneralbrigham.org/en/home-exercise-improves-knee-pain", "Mass General Brigham") + ".",
]

MN_TL = [
 ("1948", "Fairbank, menisküsü çıkarılan dizlerin röntgenlerinde eklem aralığının daralması ve kemik kenarlarında çıkıntılar gibi değişiklikler tarif etti."),
 ("2008", "50–90 yaş arası kişilerin diz MR'larını inceleyen bir çalışmada (NEJM) menisküs yırtığı yaşa ve cinsiyete göre %19–56 sıklıkta bulundu; yırtığı olanların %61'inde son bir ayda hiç diz şikâyeti yoktu."),
 ("2013", "Finlandiya'da 35–65 yaş arası 146 kişiyle yapılan FIDELITY çalışmasında (NEJM) artroskopik menisküs kesimi sahte (plasebo) ameliyatla karşılaştırıldı; 1 yılın sonunda iki grupta da şikâyetler benzer şekilde azaldı."),
 ("2016", "Norveç'te 35–60 yaş arası 140 kişiyle yapılan çalışmada (BMJ) 12 haftalık denetimli egzersiz programı ile artroskopik menisküs kesimi arasında 2 yılda klinik olarak anlamlı bir fark bulunmadı; 3. ayda uyluk kas gücü egzersiz grubunda daha fazla artmıştı."),
 ("2017", "Avrupa'dan 84 cerrah ve bilim insanının katıldığı ESSKA menisküs uzlaşı raporu yayımlandı: 35 yaş üstünde belirgin bir yaralanma olmadan oluşan yırtıklarda artroskopik menisküs kesimi ilk tedavi olarak önerilmiyor, en az 3 ay sonra şikâyetler sürüyorsa düşünülebilir; MR ilk incelemede gerekli görülmüyor."),
 ("2017", "Uluslararası bir uzman paneli (BMJ), yıpranmaya bağlı diz sorunlarında (menisküs yırtığı dahil) artroskopik ameliyatın yapılmamasını güçlü şekilde önerdi."),
 ("2018", "Amerikan Fizyoterapi Derneği'nin (APTA) ortopedi biriminin menisküs ve kıkırdak kılavuzu (JOSPT) güncellendi: menisküs yırtığında ve ameliyattan sonra denetimli, kademeli egzersiz B düzeyinde önerildi."),
 ("2018", "Hollanda'da 45–70 yaş arası 321 hastayla yapılan ESCAPE çalışmasında (JAMA) fizyoterapi, 2 yılda diz işlevi açısından ameliyattan geri kalmadı."),
 ("2022", "ESCAPE çalışmasının 5 yıllık sonuçlarında da fizyoterapi ameliyattan geri kalmadı; kireçlenmenin ilerlemesi iki grupta benzerdi."),
 ("2025", "Menisküs yırtığı ve diz kireçlenmesi olan 879 kişiyle yapılan TeMPO çalışmasında (NEJM), evde video ve broşürle yapılan egzersiz programına fizyoterapi seansları eklemek 3. ayda ağrıda anlamlı ek fark yaratmadı."),
]

MN_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Hastalık rehberi</p>
    <h1>Menisküs yırtığı</h1>
    <p class="lede">Menisküs, dizde uyluk kemiği ile kaval kemiği arasında yastık görevi gören C şeklindeki kıkırdaktır. Gençlerde çoğunlukla dizin burkulmasıyla, orta yaştan sonra ise çoğunlukla yıpranmayla yırtılır. Yıpranmaya bağlı yırtıklarda egzersiz tedavisi, çalışmalarda ameliyat kadar etkili bulunuyor.</p>
    <p class="meta">Son güncelleme: 6 Kasım 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>%61</b><span>MR'da menisküs yırtığı görülen 50 yaş üstü kişilerde son bir ayda hiç diz şikâyeti olmayanlar</span></div>
        <div class="stat"><b>%19–56</b><span>50–90 yaş arasında MR'da menisküs yırtığı görülme sıklığı; yaşa ve cinsiyete göre değişiyor</span></div>
        <div class="stat"><b>12 hafta</b><span>İki yıllık takipte ameliyat kadar etkili bulunan denetimli egzersiz programının süresi</span></div>
        <div class="stat"><b>5 yıl</b><span>Fizyoterapinin ameliyattan geri kalmadığını gösteren ESCAPE çalışmasının takip süresi</span></div>
      </div>
      {g_toc([("nedir", "Burkulma mı, yıpranma mı?"), ("tani", "Nasıl tanınır?"), ("ameliyat", "Ameliyat mı, egzersiz mi?"), ("tarihce", "Geçmişten bugüne"), ("tedavi", "Tedavi seçenekleri"), ("egzersizler", "Egzersizler"), ("videolar", "Videolar"), ("sss", "Sık sorulan sorular"), ("uyari", "Uyarı işaretleri")])}
    </div>
  </section>

  <section id="nedir">
    <div class="wrap two">
      <div>
        <h2>Burkulma mı, yıpranma mı?</h2>
        <p class="soft">Her dizde iç ve dış olmak üzere iki menisküs bulunur. Yük dağıtır, eklemi korur ve dize denge sağlar. Gençlerde ve sporcularda yırtık çoğunlukla ayak yerdeyken dizin dönmesiyle oluşur; ön çapraz bağ yaralanmasıyla birlikte olabilir. Orta yaştan sonra ise belirgin bir olay olmadan, yıpranmayla ortaya çıkan yırtıklar daha sıktır ve çoğu zaman kireçlenmenin erken bir parçasıdır.</p>
        <p class="soft">MR'da yırtık görülmesi, ağrının nedeninin o yırtık olduğu anlamına gelmez: 50–90 yaş arasında şikâyeti olmayan pek çok kişide de menisküs yırtığı bulunur.</p>
      </div>
      <div>
        <h2>Belirtiler</h2>
        <ul class="dots">
          <li>Dizin iç ya da dış yan tarafında, eklem çizgisi boyunca ağrı</li>
          <li>Şişlik; burkulmadan birkaç saat sonra ya da ertesi gün ortaya çıkabilir</li>
          <li>Çömelirken, dönerken ve merdiven inerken artan ağrı</li>
          <li>Takılma hissi ya da dizin tam açılamaması</li>
          <li>Dizin boşalması, güvensizlik hissi</li>
        </ul>
      </div>
    </div>
  </section>

  <section id="tani">
    <div class="wrap">
      <h2>Nasıl tanınır?</h2>
      <p class="soft">Tanı çoğunlukla öykü ve muayeneyle konur. Tek bir muayene testi tek başına yeterince güvenilir değildir; bulgular birlikte değerlendirilir.</p>
      <div class="kinds">
        <div class="kind"><h3>Muayene testleri</h3><p>Eklem çizgisine bastırınca ağrı, sırtüstü yatarken tam bükülen dizi döndürerek açarken ağrı ya da klik sesi (McMurray testi) ve tek ayak üzerinde dizi hafifçe (yaklaşık 20°) bükerek gövdeyi sağa sola döndürürken ağrı (Thessaly testi) menisküs yırtığını düşündürür. ABD fizyoterapi kılavuzunun aktardığı verilere göre McMurray testi yırtıkların yaklaşık %55'ini, eklem çizgisi hassasiyeti %76'sını yakalıyor. Bu testler hekim ya da fizyoterapist tarafından yapılır; evde denemeyin.</p></div>
        <div class="kind"><h3>MR ne zaman?</h3><p>ESSKA uzlaşı raporuna göre yıpranmaya bağlı yırtık şüphesinde MR genellikle ilk incelemede gerekmez; diz röntgeni kireçlenme tanısını desteklemek ya da nadir başka sorunları görmek için yararlıdır. MR'da yırtık görülmesi ağrının nedeninin o yırtık olduğunu göstermez.</p></div>
        <div class="kind"><h3>Yıpranma mı, yaralanma mı?</h3><p>ESSKA, 35 yaş üstünde belirgin bir yaralanma olmadan ortaya çıkan yırtıkları yıpranmaya bağlı (dejeneratif) kabul ediyor. Ani bir burkulmayla oluşan yırtıklar ise ayrı değerlendirilir; bunlarda bağ yaralanması da olabilir ve bazıları dikilerek onarılabilir.</p></div>
      </div>
    </div>
  </section>

  <section id="ameliyat">
    <div class="wrap">
      <h2>Ameliyat mı, egzersiz mi?</h2>
      <p class="soft">Norveç'te 35–60 yaş arası, yıpranmaya bağlı menisküs yırtığı olan 140 kişiyle yapılan bir çalışmada 12 haftalık denetimli egzersiz programı ile artroskopik menisküs kesimi (parsiyel menisektomi) karşılaştırıldı. İki yılın sonunda gruplar arasında klinik olarak anlamlı bir fark bulunmadı; 3. ayda uyluk kas gücü egzersiz grubunda daha fazla artmıştı.</p>
      <p class="soft">Hollanda'da 45–70 yaş arası 321 hastayla yapılan ESCAPE çalışmasında da fizyoterapi, hem 2 yılda hem 5 yılda ameliyattan geri kalmadı ve iki grupta kireçlenmenin ilerlemesi benzerdi. Fizyoterapi grubundaki hastaların yaklaşık üçte biri sonradan ameliyat olmayı seçti.</p>
      <p class="soft">Finlandiya'da 146 kişiyle yapılan FIDELITY çalışmasında ise ameliyat sahte (plasebo) ameliyatla karşılaştırıldı; 1 yılın sonunda iki grupta da şikâyetler benzer şekilde azaldı.</p>
      <div class="callout">
        <p>Uluslararası bir uzman panelinin 2017'de BMJ'de yayımlanan kılavuzu, yıpranmaya bağlı diz sorunlarında (menisküs yırtığı dahil) artroskopik ameliyatın yapılmamasını güçlü şekilde öneriyor. Öneri, takılma gibi belirtiler olduğunda ya da şikâyetler aniden başladığında da geçerli. Gerçekten kilitlenip tam açılamayan diz ile gençlerde spor yaralanmaları ve ciddi travmalar ise bu önerinin kapsamı dışında; bunlar bir ortopedi uzmanınca ayrıca değerlendirilir.</p>
      </div>
    </div>
  </section>

  <section id="tarihce">
    <div class="wrap">
      <p class="eyebrow">Geçmişten bugüne</p>
      <h2>Menisküsü korumaya doğru</h2>
      <p class="soft">Uzun yıllar yırtık menisküsün çıkarılması yaygın bir tedaviydi. Son yirmi yılın araştırmaları, yıpranmaya bağlı yırtıklarda ameliyatın egzersizden üstün olmadığını gösterdi.</p>
      {g_tl(MN_TL)}
    </div>
  </section>

  <section id="tedavi">
    <div class="wrap">
      <h2>Tedavi</h2>
      <ul class="tx">
        <li><b>Egzersiz</b><span>Uyluğun ön ve arka kasları ile kalça kaslarını güçlendiren, denge ve diz kontrolünü geliştiren egzersizler tedavinin temelidir. Çalışmalarda programlar genellikle 12 hafta sürdü.</span></li>
        <li><b>Yükü ayarlama</b><span>Ağrıyı belirgin artıran derin çömelme, diz üstü oturma ve ani dönüşler bir süre azaltılır; yürüyüş ve günlük hareket sürdürülür.</span></li>
        <li><b>Ağrı kontrolü</b><span>Soğuk uygulama ağrılı dönemde egzersize devam etmeyi kolaylaştırabilir. Ağrı kesicilerden hangisinin uygun olduğunu hekiminize sorun.</span></li>
        <li><b>Kilo kontrolü</b><span>Fazla kiloların verilmesi diz ekleminin yükünü azaltır.</span></li>
        <li><b>Ameliyat</b><span>Kilitlenen diz, genç hastalarda travmatik yırtıklar ve düzenli egzersize rağmen düzelmeyen şikâyetler ortopedi uzmanıyla değerlendirilir. Bazı yırtıklar kesilmek yerine dikilerek onarılabilir.</span></li>
      </ul>
      <h3 class="g-h3">Tedavi seçenekleri: kaynaklar ne diyor?</h3>
      <p class="soft">Avrupa Spor Travmatolojisi, Diz Cerrahisi ve Artroskopi Derneği'nin (ESSKA) uzlaşı raporu (2017), BMJ'de yayımlanan uluslararası kılavuz (2017) ve Amerikan Fizyoterapi Derneği'nin (APTA) ortopedi biriminin menisküs ve kıkırdak kılavuzu (JOSPT, 2018) yan yana. Parantez içindeki harfler JOSPT kılavuzundaki öneri düzeyidir (A güçlü, B orta, C zayıf kanıt). ESSKA ve BMJ önerileri yıpranmaya bağlı yırtıkları kapsıyor; tedavi kişiye göre seçilir.</p>
      <div class="kinds g-cmp">
        <div class="kind"><h3>Tanı ve görüntüleme</h3><dl><dt>ESSKA</dt><dd>MR genellikle ilk incelemede gerekmez; röntgen kireçlenme tanısını desteklemek için yararlıdır.</dd><dt>JOSPT</dt><dd>Eklem çizgisi hassasiyeti, McMurray ve Thessaly testleri gibi öykü ve muayene bulguları birlikte değerlendirilir.</dd></dl></div>
        <div class="kind"><h3>Egzersiz</h3><dl><dt>ESSKA</dt><dd>Ameliyatsız tedavi ilk seçenektir.</dd><dt>JOSPT</dt><dd>Menisküs yırtığında ve ameliyattan sonra denetimli, kademeli hareket egzersizleri, diz ve kalça kaslarına kademeli güçlendirme ve nöromüsküler eğitim (B).</dd></dl></div>
        <div class="kind"><h3>Artroskopik menisküs kesimi</h3><dl><dt>ESSKA</dt><dd>İlk tedavi olarak önerilmez; standart muayene ve röntgen değerlendirmesinden sonra, en az 3 ay ağrı ya da takılma gibi belirtiler sürerse düşünülebilir; belirgin takılma ya da kilitlenme belirtileri olanlarda daha erken önerilebilir.</dd><dt>BMJ</dt><dd>Yıpranmaya bağlı diz sorunlarında, takılma belirtileri ya da ani başlangıç olsa da yapılmaması güçlü şekilde öneriliyor; gerçekten kilitlenen diz kapsam dışı.</dd></dl></div>
        <div class="kind"><h3>Ameliyattan sonra</h3><dl><dt>JOSPT</dt><dd>Artroskopik menisküs kesiminden sonra klinikte denetimli egzersiz programı ve ev programını bağımsız yapabilmek için eğitim (B); menisküs ameliyatından sonra kas uyarımı (NMES) ve biyogeri bildirim (B).</dd></dl></div>
      </div>
    </div>
  </section>

  <section id="egzersizler">
    <div class="wrap">
      <p class="eyebrow">Evde egzersiz</p>
      <h2>Menisküs için altı egzersiz</h2>
      <p class="soft">Egzersiz sırasında hafif ve katlanılabilir bir ağrı olabilir; ağrı ve şişlik ertesi gün artmıyorsa devam edin, artarsa tekrar sayısını azaltın. Yeni bir yaralanmadan sonraki ilk günlerde hareketleri zorlamadan yapın. Diz kilitlenirse egzersizi bırakıp başvurun.</p>
      {ex_grid(["mn_quad", "mn_slr", "mn_kext", "mn_bridge", "mn_wall", "mn_sls"])}
    </div>
  </section>

  <section id="videolar">
    <div class="wrap">
      <p class="eyebrow">Video</p>
      <h2>Menisküs ve diz için videolar</h2>
      <p class="soft">ABD'li fizyoterapistler Bob Schrupp ve Brad Heineck'in YouTube kanalından. Videolar İngilizcedir; oynatıcıda Ayarlar → Altyazılar → Otomatik çevir → Türkçe seçebilirsiniz.</p>
      <div class="vids">
        <div class="vid">
          {vbox("ucUGxOHdDvQ", "Menisküs egzersizleri videosunu oynat", "Meniscus Tear Top 3 Rehab Exercises")}
          <h3>Menisküs yırtığında üç temel egzersiz</h3>
          <p>Menisküs yırtığından sonra rehabilitasyonun ilk adımları.</p>
        </div>
        <div class="vid">
          {vbox("iL-swm4th_o", "Ameliyatsız tedavi videosunu oynat", "Treating Knee Arthritis Without Surgery")}
          <h3>Ameliyatsız diz tedavisi</h3>
          <p>Yıpranmaya bağlı diz sorunlarında ameliyatsız tedavi yaklaşımı.</p>
        </div>
      </div>
      <p class="meta">Videolar Bob &amp; Brad kanalına aittir. Kanal hakkında: <a href="https://www.startribune.com/meet-the-minnesota-physical-therapists-who-have-become-youtube-superstars/508806552" target="_blank" rel="noopener">Star Tribune, 19 Nisan 2019</a>.</p>
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(MN_FAQ)}
    </div>
  </section>

  <section id="uyari">
    <div class="wrap">
      <h2>Ne zaman hemen başvurmalı?</h2>
      <p class="soft">Menisküs yırtığı çoğu zaman acil bir durum değildir. Şu durumlarda ise beklemeden başvurun.</p>
      <p class="soft"><strong>Aynı gün ya da acil servise:</strong></p>
      <ul class="dots redflags">
        <li>Ateş olsun ya da olmasın, dizde birden başlayan kızarıklık, sıcaklık, belirgin şişlik ve dizi oynatamama; özellikle diz ameliyatı ya da eklem içi iğneden sonra (eklem iltihabı olabilir)</li>
        <li>Yaralanmadan sonraki ilk saatlerde dizin hızla ve belirgin biçimde şişmesi ya da bacağa hiç yük verememe (kırık ya da bağ yaralanması olabilir)</li>
        <li>Yaralanmadan sonra ayakta uyuşma, karıncalanma, soğukluk ya da solukluk ya da dizde belirgin şekil bozukluğu</li>
        <li>Dizin kilitlenip düzeltilememesi</li>
        <li>Baldırda şişlik, ağrı ve kızarıklık (pıhtı olabilir); buna nefes darlığı ya da göğüs ağrısı eklenirse hemen <strong>112</strong>'yi arayın</li>
      </ul>
      <p class="soft"><strong>Birkaç gün içinde bir hekime:</strong></p>
      <ul class="dots redflags">
        <li>Dizin sık sık boşalması, düşmelere yol açması</li>
        <li>Egzersize rağmen birkaç hafta içinde düzelmeyen ya da giderek artan ağrı ve şişlik</li>
        <li>Dinlenmekle geçmeyen gece ağrısı ya da nedensiz kilo kaybı</li>
      </ul>
      {CTA_CARD("Diz ağrınız", "menisküs yırtığı")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(MN_SRC)}
    </div>
  </section>
</main>'''

page("menisku-yirtigi.html", "Menisküs Yırtığı",
     "Menisküs yırtığı nedir, nasıl tanınır, her yırtık ameliyat gerektirir mi? MR bulgusu ne anlama gelir, egzersiz ne kadar etkili? Kılavuz karşılaştırması, kısa tarihçe, evde altı egzersiz ve uyarı işaretleri.",
     "menisku-yirtigi.html", NECK_CSS, MN_BODY, YT_JS,
     seo_title="Menisküs Yırtığı: Ameliyat Gerekir mi? Tedavi ve Egzersizler | İhsan Eren",
     condition="Menisküs yırtığı", faq_items=MN_FAQ)

# ============================================================== FİBROMİYALJİ
_ex2("fb_sts", "sts", "Sandalyeden kalkıp oturma", "Duvara dayalı sağlam bir sandalyenin ön kısmına oturun. Ayağa kalkın ve kontrollü şekilde oturun. Zorlanıyorsanız ellerinizle dizlerinizden ya da kolçaklardan destek alın.", "5–10 tekrar, 1–2 set")
_ex2("fb_row", "row", "Lastik bantla kürek çekme", "Lastik bandı göğüs hizasında sağlam bir yere bağlayın. Dirseklerinizi gövdenize yakın tutarak bandı geriye çekin, kürek kemiklerinizi birbirine yaklaştırın ve yavaşça bırakın. Hafif bir bantla başlayın.", "8–10 tekrar, 1–2 set")
_ex2("fb_bridge", "bridge", "Köprü", "Sırtüstü yatın, dizleriniz bükülü, ayaklarınız yerde. Kalçanızı sıkarak yavaşça kaldırın, 2–3 saniye bekleyip indirin.", "8–10 tekrar")
_ex2("fb_cat", "cat", "Kedi-deve", "Ellerinizin ve dizlerinizin üzerinde durun. Nefes verirken sırtınızı yukarı doğru yuvarlayın, nefes alırken belinizi yavaşça aşağı bırakın. Hareketi yavaş ve rahat bir aralıkta yapın.", "8–10 tekrar")
_ex2("fb_side", "side", "Boyun yana germe", "Dik oturun. Bir elinizle sandalyenin kenarını tutun ve kulağınızı karşı omzunuza doğru yavaşça yaklaştırın. Boynunuzun yanında hafif bir gerginlik hissedin; omzunuzu kaldırmayın.", "20–30 saniye, her iki yana 2 kez")

FB_FAQ = [
 ("Fibromiyalji gerçek bir hastalık mı?", "Evet. Ağrı gerçektir; fibromiyaljideki ağrının kaynağı kaslarda ya da eklemlerde bir hasar değil, sinir sisteminin ağrı sinyallerini işleme biçimindeki değişikliktir. Bu yüzden kan tahlilleri ve görüntülemeler çoğunlukla normal çıkar. Yine de kireçlenme gibi başka bir ağrı nedeni de eşlik edebilir; yeni ya da farklı bir ağrıyı hekiminize gösterin."),
 ("Egzersiz yapınca ağrım artıyor, yine de devam etmeli miyim?", "Evet, ama dozu ayarlayarak. İlk haftalarda hafif bir artış olağandır ve vücut alıştıkça genellikle azalır. Ağrı ertesi gün belirgin şekilde artmışsa bir sonraki seansta süreyi ve yoğunluğu azaltın; tamamen bırakmayın. Ağrı birkaç gün içinde azalmıyorsa, şişlik ya da yeni bir ağrı varsa hekiminize ya da fizyoterapistinize danışın."),
 ("Hangi egzersiz daha iyi?", "Düzenli yapabileceğiniz egzersiz. Aerobik egzersizin, güçlendirmenin ve su içi egzersizin faydası gösterildi; tai chi de bir çalışmada aerobik egzersiz kadar ya da daha etkili bulundu. Yürüyüşü birkaç güçlendirme hareketiyle birleştirmek iyi bir başlangıçtır."),
 ("İlgi ve şefkat de tedavinin bir parçası mı?", "Kılavuzlar buna yakın bir şey söylüyor: hastayı dinlemek, ağrısının gerçek olduğunu kabul etmek, tanıyı açıkça konuşmak ve tedaviyi birlikte planlamak öneriliyor. Fransa'nın 2025 önerisi dinlemeyi ve acıyı tanımayı tedaviye katılımın ön koşulu sayıyor. Farklı hastalıklarda yapılan çalışmalarda empatik görüşmelerin ağrıyı küçük ölçüde azalttığı görüldü. Ama ilgi ve anlayış egzersizin yerine geçmez; ikisi birlikte yürür."),
 ("Fibromiyalji geçer mi?", "Genellikle uzun süreli bir durumdur ve şikâyetler dönem dönem artıp azalabilir. Düzenli egzersiz, uyku düzeni ve ağrıyla başa çıkma becerileriyle birçok kişide belirtiler hafifleyebilir."),
]

FB_SRC = [
 "Galvez-Sánchez CM, Reyes del Paso GA. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC7230253", "Diagnostic criteria for fibromyalgia: critical review and future perspectives") + ". J Clin Med. 2020;9(4):1219.",
 "National Institute for Health and Care Excellence. " + ext("https://nice.org.uk/guidance/ng193/resources/chronic-pain-primary-and-secondary-in-over-16s-assessment-of-all-chronic-pain-and-management-of-chronic-primary-pain-pdf-66142080468421", "Chronic pain (primary and secondary) in over 16s: assessment of all chronic pain and management of chronic primary pain (NG193)") + ". 7 Nisan 2021.",
 ext("https://lin-web.clarkson.edu/~lrussek/2016FMS.pdf", "2016 fibromyalgia diagnostic criteria (form)") + ". Clarkson University.",
 "Macfarlane GJ, Kronisch C, Dean LE, et al. " + ext("https://abdn.elsevierpure.com/en/publications/eular-revised-recommendations-for-the-management-of-fibromyalgia/", "EULAR revised recommendations for the management of fibromyalgia") + ". Ann Rheum Dis. 2017;76(2):318-328.",
 "Bidonde J, Busch AJ, Schachter CL, et al. " + ext("https://www.cochrane.org/evidence/CD012700_aerobic-exercise-adults-fibromyalgia", "Aerobic exercise training for adults with fibromyalgia") + ". Cochrane Database Syst Rev. 2017;6:CD012700.",
 "Wang C, Schmid CH, Fielding RA, et al. " + ext("https://www.nccih.nih.gov/research/research-results/tai-chi-has-similar-or-greater-benefits-than-aerobic-exercise-for-fibromyalgia-study-shows", "Effect of tai chi versus aerobic exercise for fibromyalgia: comparative effectiveness randomized controlled trial") + ". BMJ. 2018;360:k851.",
 "Deare JC, Zheng Z, Xue CCL, et al. " + ext("https://www.cochrane.org/evidence/CD007070_acupuncture-fibromyalgia", "Acupuncture for treating fibromyalgia") + ". Cochrane Database Syst Rev. 2013;(5):CD007070.",
 "Heidari F, Afshari M, Moosazadeh M. " + ext("https://link.springer.com/article/10.1007/s00296-017-3725-2", "Prevalence of fibromyalgia in general population and patients, a systematic review and meta-analysis") + ". Rheumatol Int. 2017;37(9):1527-1539.",
 "Wolfe F, Clauw DJ, Fitzcharles MA, et al. " + ext("https://doi.org/10.1016/j.semarthrit.2016.08.012", "2016 Revisions to the 2010/2011 fibromyalgia diagnostic criteria") + ". Semin Arthritis Rheum. 2016;46(3):319–329.",
 "Evcik D, Ketenci A, Sindel D. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC6706830", "The Turkish Society of Physical Medicine and Rehabilitation (TSPMR) guideline recommendations for the management of fibromyalgia syndrome") + ". Turk J Phys Med Rehabil. 2019;65(2):111-123.",
 "Deutsche Schmerzgesellschaft. " + ext("https://register.awmf.org/assets/guidelines/145-004k_S3_Fibromyalgiesyndrom_2019-07-abgelaufen.pdf", "Definition, Pathophysiologie, Diagnostik und Therapie des Fibromyalgiesyndroms (S3-Leitlinie, AWMF 145/004, Kurzfassung)") + ". 20 Mart 2017; güncellenmesi sürüyor.",
 "Haute Autorité de Santé. " + ext("https://has-sante.fr/jcms/p_3634512/fr/fibromyalgie-de-l-adulte-conduite-diagnostique-et-strategie-therapeutique", "Fibromyalgie de l'adulte: conduite diagnostique et stratégie thérapeutique") + ". Temmuz 2025.",
 "Häuser W, Bernardy K, Arnold B, Offenbächer M, Schiltenwolf M. " + ext("https://doi.org/10.1002/art.24276", "Efficacy of multicomponent treatment in fibromyalgia syndrome: a meta-analysis of randomized controlled clinical trials") + ". Arthritis Rheum. 2009;61(2):216-224.",
 "Howick J, Moscrop A, Mebius A, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC6047264", "Effects of empathic and positive communication in healthcare consultations: a systematic review and meta-analysis") + ". J R Soc Med. 2018;111(7):240-252.",
 "Bontempo AC, Bontempo JM, Duberstein PR. " + ext("https://pubmed.ncbi.nlm.nih.gov/40310228/", "Ignored, dismissed, and minimized: understanding the harmful consequences of invalidation in health care. A systematic meta-synthesis of qualitative research") + ". Psychol Bull. 2025;151(4):399-427.",
 "Colombo B, Zanella E, Galazzi A, Arcadi P. " + ext("https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12460976/", "The experience of stigma in people affected by fibromyalgia: a metasynthesis") + ". J Adv Nurs. 2025. doi:10.1111/jan.16773.",
]

FB_TL = [
 ("1904", "Gowers, kaslarda iltihap olduğu düşüncesiyle bu tür yaygın ağrılar için \"fibrositis\" terimini kullandı; sonraki doku incelemeleri bu iltihabı doğrulamadı."),
 ("1976", "\"Fibromiyalji\" terimi Hench tarafından kullanıldı; ilk tanı ölçütleri 1977'de ve 1981'de önerildi."),
 ("1990", "Amerikan Romatoloji Koleji'nin (ACR) ölçütleri: yaygın ağrıyla birlikte vücuttaki 18 hassas noktanın en az 11'inde basınçla ağrı. Bu ölçütler resmî tanınırlık için önemli bir adımdı, ama sonra günlük kullanımda pratik olmadığı için eleştirildi."),
 ("2010", "ACR'nin yeni ölçütleri hassas nokta muayenesinin yerine Yaygın Ağrı İndeksi'ni ve Belirti Şiddeti Ölçeği'ni getirdi."),
 ("2016", "Ölçütler yeniden düzenlendi: 5 bölgeden en az 4'ünde ağrı aranıyor ve tanı başka hastalıkların varlığından bağımsız konabiliyor."),
 ("2016", "Avrupa Romatoloji Birliği (EULAR), 12 Avrupa ülkesinden uzmanlarla 107 sistematik derlemeyi inceleyerek önerilerini güncelledi: güçlü öneri alan tek tedavi egzersiz oldu."),
 ("2017", "13 çalışmayı ve 839 kişiyi kapsayan Cochrane derlemesi: aerobik egzersiz muhtemelen yaşam kalitesini iyileştirdi; ağrıyı ve günlük işlevi de bir miktar iyileştirebileceği görüldü (kanıtın kesinliği düşük ile orta arasında)."),
 ("2018", "226 kişiyle yapılan çalışmada (BMJ) tai chi, aerobik egzersiz kadar ya da daha fazla yarar sağladı."),
 ("2019", "Türkiye Fiziksel Tıp ve Rehabilitasyon Derneği 46 uzmanın uzlaşısıyla ulusal önerilerini yayımladı: çok disiplinli ya da disiplinlerarası tedavi, kişiye göre egzersiz ve hastalıkla başa çıkma eğitimi güçlü öneri aldı."),
 ("2021", "İngiltere'nin ulusal sağlık kılavuzu kurumu NICE, fibromiyaljinin de dahil olduğu kronik birincil ağrı kılavuzunu yayımladı: gözetimli grup egzersiz programı önerildi; TENS, ultrason ve enterferansiyel akım önerilmedi."),
 ("2025", "Fransa Sağlık Yüksek Otoritesi (HAS) fibromiyalji için ilk iyi uygulama önerisini yayımladı: hastayı dinlemek ve acısını tanımak tedavinin ön koşulu; ilk sırada fiziksel aktivite, gerekirse uzman eşliğinde; bakımı aile hekimi koordine ediyor, gerektiğinde kronik ağrı merkezine başvuruluyor."),
]

FB_CY_CSS = """
  .cy-grid{display:grid;grid-template-columns:auto minmax(0,1fr);gap:34px;align-items:center;margin:22px 0 8px}
  @media (max-width:760px){.cy-grid{grid-template-columns:1fr;gap:14px;justify-items:center}}
  .cy-fig{margin:0;max-width:340px}
  @media (max-width:380px){.cy-r{transform:scale(.9);transform-origin:top center;margin-bottom:-34px}}
  .cy-fig figcaption{margin-top:10px;font-size:13.5px;line-height:1.5;color:var(--muted);text-align:center}
  .cy-r{--R:142px;--Rm:82px;position:relative;width:340px;height:340px;max-width:100%}
  .cy-o,.cy-m{position:absolute;left:50%;top:50%;border-radius:50%;transform:translate(-50%,-50%)}
  .cy-o{width:calc(var(--R) * 2);height:calc(var(--R) * 2);border:2px dashed rgba(143,164,118,.55);animation:cySpin 80s linear infinite}
  .cy-m{width:calc(var(--Rm) * 2);height:calc(var(--Rm) * 2);border:2px solid rgba(216,178,94,.55);background:radial-gradient(circle,rgba(216,178,94,.10),transparent 70%)}
  .cy-t{position:absolute;left:50%;top:50%;white-space:nowrap;font-size:12.5px;line-height:1;padding:6px 9px;border-radius:999px;background:var(--ground-2);border:1px solid rgba(143,164,118,.6);color:var(--ink);
    transform:translate(-50%,-50%) rotate(var(--a)) translateY(calc(var(--R) * -1)) rotate(calc(var(--a) * -1))}
  .cy-tm{border-color:rgba(216,178,94,.7);color:var(--foil);transform:translate(-50%,-50%) rotate(calc(var(--a) + 60deg)) translateY(calc(var(--Rm) * -1)) rotate(calc((var(--a) + 60deg) * -1))}
  .cy-i{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:82px;height:82px;border-radius:50%;display:grid;place-content:center;text-align:center;background:var(--foil);color:var(--ground);box-shadow:0 0 0 6px rgba(216,178,94,.16);animation:cyBeat 4.8s ease-in-out infinite}
  .cy-i b{font-family:var(--display);font-weight:400;font-size:22px;line-height:1}
  .cy-i small{font-size:10.5px;line-height:1.2;margin-top:3px;max-width:70px}
  @keyframes cySpin{to{transform:translate(-50%,-50%) rotate(360deg)}}
  @keyframes cyBeat{0%,100%{box-shadow:0 0 0 6px rgba(216,178,94,.16)}50%{box-shadow:0 0 0 12px rgba(216,178,94,.06)}}
  .cy-list{list-style:none;margin:0;padding:0;display:grid;gap:12px;max-width:62ch}
  .cy-list li{border-left:3px solid var(--foil);padding:4px 0 4px 14px;color:var(--ink-soft);font-size:15.5px}
  .cy-list b{display:block;color:var(--ink);font-size:16.5px;margin-bottom:2px}
"""

FB_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Hastalık rehberi</p>
    <h1>Fibromiyalji</h1>
    <p class="lede">Vücudun birçok yerinde süren yaygın ağrı, yorgunluk ve dinlendirmeyen uykuyla seyreden bir durumdur. Ağrı gerçektir; fibromiyalji kaslarda ya da eklemlerde hasar yapmaz, sinir sisteminin ağrıyı işleme biçiminin değiştiği düşünülmektedir. Tedavide en güçlü kanıta sahip yöntem egzersizdir.</p>
    <p class="meta">Son güncelleme: 1 Aralık 2026</p>
  </div>
</header>
<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>%2</b><span>Toplumda fibromiyalji görülme sıklığı (yaklaşık %1,8); kadınlarda çok daha sık</span></div>
        <div class="stat"><b>Egzersiz</b><span>Avrupa Romatoloji Birliği'nin (EULAR) önerilerinde güçlü öneri alan tek tedavi</span></div>
        <div class="stat"><b>107</b><span>EULAR'ın önerilerini hazırlarken incelediği sistematik derleme sayısı</span></div>
        <div class="stat"><b>226</b><span>Tai chi'nin aerobik egzersiz kadar ya da daha etkili bulunduğu çalışmadaki hasta sayısı</span></div>
      </div>
      {g_toc([("nedir", "Nedir?"), ("tani", "Tanı ölçütleri"), ("egzersiz", "Egzersiz neden temel tedavi?"), ("tarihce", "Geçmişten bugüne"), ("tedavi", "Tedavi seçenekleri"), ("cok-yonlu", "Çok yönlü tedavi"), ("egzersizler", "Egzersizler"), ("videolar", "Video"), ("akupunktur", "Akupunktur"), ("sss", "Sık sorulan sorular"), ("uyari", "Uyarı işaretleri")])}
    </div>
  </section>
  <section id="nedir">
    <div class="wrap two">
      <div>
        <h2>Nedir?</h2>
        <p class="soft">Fibromiyaljide beyin ve omurilik ağrı sinyallerine karşı aşırı duyarlı hale gelir; normalde rahatsız etmeyecek uyarılar ağrılı algılanır. Neden tam olarak bilinmiyor; genetik yatkınlık, uzun süreli stres, uyku bozukluğu, geçirilmiş enfeksiyonlar ya da başka ağrılı hastalıklar tetikleyici olabilir.</p>
        <p class="soft">Tanı, belirtilerin en az 3 aydır sürmesine, yaygın ağrının ve eşlik eden belirtilerin muayenede değerlendirilmesine dayanır. Benzer belirtilere yol açabilecek hastalıklar (tiroit hastalıkları, romatizmal hastalıklar, vitamin eksiklikleri gibi) muayene ve gerekirse kan testleriyle araştırılır. Ancak 2016'da güncellenen tanı ölçütlerine göre fibromiyalji başka bir hastalıkla birlikte de bulunabilir; başka bir tanının olması fibromiyalji tanısını geçersiz kılmaz. Tanıyı koyduracak tek bir kan testi ya da görüntüleme yoktur.</p>
      </div>
      <div>
        <h2>Belirtiler</h2>
        <ul class="dots">
          <li>Vücudun iki yanında, belin üstünde ve altında süren yaygın ağrı</li>
          <li>Dinlenmekle geçmeyen yorgunluk, dinlendirmeyen uyku</li>
          <li>Kısa süren sabah tutukluğu</li>
          <li>Dikkat ve bellek güçlüğü</li>
          <li>Baş ağrısı, huzursuz bağırsak, kaygı ve çökkünlük eşlik edebilir</li>
        </ul>
      </div>
    </div>
  </section>
  <section id="tani">
    <div class="wrap">
      <h2>Tanı ölçütleri (2016)</h2>
      <p class="soft">Fibromiyaljiyi gösteren tek bir kan testi ya da görüntüleme yoktur; tanı belirtilerin birlikte değerlendirilmesiyle konur. 2016'da yeniden düzenlenen ölçütler iki ölçek kullanır.</p>
      <div class="kinds">
        <div class="kind"><h3>Yaygın Ağrı İndeksi</h3><p>Vücuttaki 19 bölgeden kaçında ağrı olduğunu sayar (0–19 puan).</p></div>
        <div class="kind"><h3>Belirti Şiddeti Ölçeği</h3><p>Yorgunluk, dinlendirmeyen uyku ve dikkat ya da bellek güçlüğü gibi belirtilerin şiddetini puanlar (0–12 puan).</p></div>
        <div class="kind"><h3>Tanı için</h3><p>Yaygın Ağrı İndeksi 7 ya da üzeri ve Belirti Şiddeti 5 ya da üzeri, veya Yaygın Ağrı İndeksi 4–6 ve Belirti Şiddeti 9 ya da üzeri; 5 vücut bölgesinden en az 4'ünde ağrı; belirtilerin en az 3 aydır sürmesi. Tanı başka hastalıkların varlığından bağımsız konabilir.</p></div>
      </div>
      <p class="soft">Ölçütler bir yol gösterici çerçevedir; benzer belirtilere yol açabilecek başka hastalıkların araştırılması ve tanı hekim tarafından yapılır.</p>
    </div>
  </section>
  <section id="egzersiz">
    <div class="wrap">
      <h2>Egzersiz neden temel tedavi?</h2>
      <p class="soft">Avrupa Romatoloji Birliği (EULAR) 2016'da güncellediği önerilerini hazırlarken 107 sistematik derlemeyi inceledi. Güçlü öneri alan tek tedavi egzersiz oldu. Psikolojik destek, tai chi ve yoga gibi hareket temelli uygulamalar ve şiddetli ağrı ya da uyku sorunu olanlarda ilaç tedavisi daha zayıf öneriler aldı.</p>
      <p class="soft">13 çalışmayı ve 839 kişiyi kapsayan Cochrane derlemesine göre aerobik egzersiz yaşam kalitesini muhtemelen iyileştirir; ağrıyı ve günlük işlevi de biraz iyileştirebilir (kanıt düzeyi düşük–orta). ABD'de 226 fibromiyalji hastasıyla yapılan bir çalışmada ise haftada bir ya da iki kez yapılan tai chi, aerobik egzersiz kadar ya da daha fazla fayda sağladı. 24 hafta süren tai chi, 12 haftalık programdan daha etkili oldu; haftada iki kez yapmak, bir kez yapmaya göre anlamlı ek fayda getirmedi.</p>
      <div class="callout">
        <p>Fibromiyaljide egzersizin püf noktası “az başla, yavaş artır” ilkesidir. Birkaç dakikalık yürüyüşle başlayın ve süreyi her hafta biraz artırın. İlk haftalarda ağrının biraz artması olağandır ve genellikle geçicidir; kötü günlerde bırakmak yerine azaltın.</p>
      </div>
    </div>
  </section>
  <section id="tarihce">
    <div class="wrap">
      <p class="eyebrow">Geçmişten bugüne</p>
      <h2>"Fibrositis"ten bugüne</h2>
      <p class="soft">Yaygın kas ağrısı yüz yılı aşkın süredir tanımlanıyor; zamanla hem adı hem de tanı ölçütleri değişti. Son yirmi yılın çalışmaları ise tedavide egzersizin yerini netleştirdi.</p>
      {g_tl(FB_TL)}
    </div>
  </section>
  <section id="tedavi">
    <div class="wrap">
      <h2>Tedavi</h2>
      <ul class="tx">
        <li><b>Bilgilendirme</b><span>Durumun ne olduğunu ve neden ağrıdığını anlamak, ağrıyla ilgili kaygıyı azaltır ve tedavinin ilk adımıdır.</span></li>
        <li><b>Egzersiz</b><span>Yürüyüş, bisiklet ya da su içi egzersiz gibi aerobik egzersizler; güçlendirme ve esneme hareketleriyle birlikte.</span></li>
        <li><b>Hareket temelli uygulamalar</b><span>Tai chi, yoga ve qigong hem hareket hem gevşeme sağlar.</span></li>
        <li><b>Uyku düzeni</b><span>Düzenli uyku saatleri ve uyku alışkanlıkları ağrıyı ve yorgunluğu etkiler. Ayrıntılar için <a href="uyku.html">iyi uyku rehberine</a> bakın.</span></li>
        <li><b>Psikolojik destek</b><span>Bilişsel davranışçı terapi ve ağrıyla başa çıkma becerileri, özellikle kaygı ve çökkünlük eşlik ediyorsa faydalıdır. <a href="stres.html">Stres rehberi</a> de yardımcı olabilir.</span></li>
        <li><b>İlaç</b><span>Şiddetli ağrı ya da uyku sorunu olanlarda hekim bazı ilaçları düşünebilir. Hangisinin uygun olduğunu hekiminize sorun; kullandığınız bir ilacı kendi kendinize bırakmayın.</span></li>
      </ul>
      <h3 class="g-h3">Tedavi seçenekleri: kılavuzlar ne diyor?</h3>
      <p class="soft">Avrupa Romatoloji Birliği'nin (EULAR) önerileri (Ann Rheum Dis, 2017) ile İngiltere'nin NICE kronik birincil ağrı kılavuzu (2021) yan yana. EULAR önerilerini "güçlü" ve "zayıf" diye ayırıyor; NICE kılavuzu fibromiyaljiyi kronik birincil ağrının bir türü olarak ele alıyor. Tedavi kişiye göre seçilir.</p>
      <div class="kinds g-cmp">
        <div class="kind"><h3>Egzersiz</h3><dl><dt>EULAR</dt><dd>Güçlü öneri alan tek tedavi.</dd><dt>NICE</dt><dd>Gözetimli grup egzersiz programı önerilmeli.</dd></dl></div>
        <div class="kind"><h3>Hareket temelli uygulamalar</h3><dl><dt>EULAR</dt><dd>Tai chi, yoga ve qigong (zayıf öneri).</dd></dl></div>
        <div class="kind"><h3>Psikolojik destek</h3><dl><dt>EULAR</dt><dd>Bilişsel davranışçı terapi, farkındalık temelli uygulamalar ve çok bileşenli programlar (zayıf öneri).</dd><dt>NICE</dt><dd>Kabul ve kararlılık terapisi ya da bilişsel davranışçı terapi düşünülebilir.</dd></dl></div>
        <div class="kind"><h3>Akupunktur ve su içi tedavi</h3><dl><dt>EULAR</dt><dd>Akupunktur, su içi ve kaplıca tedavisi (zayıf öneri).</dd><dt>NICE</dt><dd>Belirli koşullarda tek bir kür akupunktur ya da kuru iğneleme düşünülebilir.</dd><dt>Not</dt><dd>Türkiye'de akupunkturu ve kuru iğnelemeyi yalnızca yetkili hekimler uygulayabilir.</dd></dl></div>
        <div class="kind"><h3>Masaj, kayropraktik ve biyogeri bildirim</h3><dl><dt>EULAR</dt><dd>Masaj ve biyogeri bildirim önerilmiyor (zayıf); kayropraktik güçlü şekilde önerilmiyor.</dd><dt>NICE</dt><dd>Biyogeri bildirim önerilmiyor.</dd></dl></div>
        <div class="kind"><h3>Elektrik ve ses dalgası tedavileri</h3><dl><dt>NICE</dt><dd>TENS, ultrason ve enterferansiyel akım, yarar kanıtı olmadığı için önerilmiyor.</dd></dl></div>
        <div class="kind"><h3>İlaçlar</h3><dl><dt>EULAR</dt><dd>Şiddetli ağrı ya da uyku sorununda bazı ilaçlar zayıf öneri aldı; güçlü opioidler ve kortizon güçlü şekilde önerilmiyor.</dd><dt>NICE</dt><dd>Bazı antidepresanlar düşünülebilir; parasetamol, iltihap giderici ağrı kesiciler, opioidler ve gabapentinoidler dahil epilepsi (sara) ilaçlarıyla yeni tedavi başlanmaması öneriliyor.</dd><dt>Not</dt><dd>İki kılavuz ilaçlarda farklı sonuçlara varıyor. Hangisinin uygun olduğunu hekiminize sorun; kullandığınız bir ilacı kendi kendinize bırakmayın.</dd></dl></div>
      </div>
    </div>
  </section>
  <section id="cok-yonlu">
    <div class="wrap">
      <p class="eyebrow">Güncel literatür</p>
      <h2>Çok yönlü tedavi: ilgi ve şefkat de tedavinin parçası mı?</h2>
      <p class="soft">Fibromiyalji hastalarıyla çalışan pek çok hekim ve fizyoterapist, bu hastaların egzersiz ve fizik tedavinin yanında dinlenmeye, anlaşılmaya ve şefkate de ihtiyaç duyduğunu gözlemler. Güncel kılavuzlar bu gözlemi büyük ölçüde destekliyor. Yalnız “sevgi” ya da “ilgi” yerine daha somut bir dil kullanıyorlar: hastayı dinlemek, ağrısının gerçek olduğunu kabul etmek, tanıyı açıkça konuşmak ve tedaviyi birlikte planlamak.</p>
      <p class="soft">Tedavinin kendisi için önerilen model ise çok bileşenli ya da çok disiplinli tedavi: en az bir hareket temelli yöntemin (dayanıklılık, kuvvet ya da esneklik egzersizi) en az bir psikolojik yöntemle (hasta eğitimi ya da bilişsel davranışçı terapi) birleştirilmesi ve bunun bir ekip tarafından yürütülmesi.</p>
      <div class="cy-grid">
        <figure class="cy-fig">
          <div class="cy-r" aria-hidden="true">
            <div class="cy-o"></div><div class="cy-m"></div>
            <span class="cy-t" style="--a:0deg">Hekim</span>
            <span class="cy-t" style="--a:60deg">Fizyoterapist</span>
            <span class="cy-t" style="--a:120deg">Psikolog</span>
            <span class="cy-t" style="--a:180deg">Hemşire</span>
            <span class="cy-t" style="--a:240deg">Sosyal hizmet</span>
            <span class="cy-t" style="--a:300deg">Yakınlarınız</span>
            <span class="cy-t cy-tm" style="--a:0deg">Dinlemek</span>
            <span class="cy-t cy-tm" style="--a:240deg">İnanmak</span>
            <span class="cy-t cy-tm" style="--a:120deg">Birlikte karar</span>
            <div class="cy-i"><b>Siz</b><small>ve hedefleriniz</small></div>
          </div>
          <figcaption>Çok yönlü tedavinin üç halkası: merkezde kişinin kendi hedefleri, onu çevreleyen ilişki ve en dışta ihtiyaca göre bir araya gelen ekip.</figcaption>
        </figure>
        <ul class="cy-list">
          <li><b>Siz ve hedefleriniz</b>Ağrıyı sıfırlamak yerine yürüyebilmek, çalışabilmek, uyuyabilmek gibi gerçekçi hedefler birlikte belirlenir.</li>
          <li><b>İlişki</b>Dinlemek, ağrının gerçek olduğunu kabul etmek, tanıyı ve seçenekleri açıkça konuşmak, kararları birlikte vermek.</li>
          <li><b>Ekip</b>Hekim tanıyı koyar ve tedaviyi yönetir; fizyoterapist egzersiz programını kişiye göre kurar ve ilerletir; psikolog ağrıyla, uykuyla ve stresle başa çıkma becerileri üzerinde çalışır. Gerektiğinde hemşire, sosyal hizmet uzmanı ve yakınlar da sürece katılır.</li>
        </ul>
      </div>
      <h3 class="g-h3">Kılavuzlar ne diyor?</h3>
      <div class="kinds g-cmp">
        <div class="kind"><h3>Türkiye, 2019</h3><dl><dt>Kurum</dt><dd>Türkiye Fiziksel Tıp ve Rehabilitasyon Derneği; 46 uzmanın iki turlu uzlaşısı.</dd><dt>Öneri</dt><dd>Çok disiplinli ya da disiplinlerarası tedavi: güçlü öneri, en yüksek kanıt düzeyi.</dd><dt>Ayrıca</dt><dd>Kişiye göre aerobik ve güçlendirme egzersizi ile hastalıkla başa çıkma eğitimi güçlü öneri aldı; eğitimin tek başına yeterli olmadığı, tedavi planının parçası olması gerektiği vurgulandı.</dd></dl></div>
        <div class="kind"><h3>Almanya, 2017</h3><dl><dt>Kurum</dt><dd>Disiplinlerarası ulusal kılavuz (S3); geçerlilik süresi doldu, güncellenmesi sürüyor.</dd><dt>Öneri</dt><dd>Çok bileşenli tedavi önerilmeli (güçlü öneri): en az bir hareket temelli yöntem ile en az bir psikolojik yöntem birlikte.</dd><dt>İlişki</dt><dd>Tanı hastaya açıkça söylenmeli; yakınmalarının gerçek olduğu ve kendi etkinliğinin belirtileri hafifletebileceği anlatılmalı; hedefler birlikte ve gerçekçi biçimde belirlenmeli.</dd></dl></div>
        <div class="kind"><h3>İngiltere, 2021</h3><dl><dt>Kurum</dt><dd>NICE kronik ağrı kılavuzu (fibromiyalji kronik birincil ağrı içinde).</dd><dt>Öneri</dt><dd>Kronik ağrısı olan kişiyle iş birliğine dayalı ve destekleyici bir ilişki kurulmalı.</dd><dt>Değerlendirme</dt><dd>Kişi merkezli: ağrının kişinin hayatını, hayatının da ağrıyı nasıl etkilediği sorulmalı.</dd></dl></div>
        <div class="kind"><h3>Fransa, 2025</h3><dl><dt>Kurum</dt><dd>Sağlık Yüksek Otoritesi (HAS); fibromiyalji için ilk iyi uygulama önerisi (2010'da bir durum değerlendirmesi raporu yayımlamıştı).</dd><dt>İlişki</dt><dd>Hastayı dinlemek ve acısını tanımak, tedaviye katılımının ön koşulu sayılıyor.</dd><dt>Basamaklar</dt><dd>İlk sırada fiziksel aktivite; etkinlik düzeyi yetersizse uzman eşliğinde, kişinin zamanla tek başına güvenle sürdürebileceği bir program. Bakımı aile hekimi koordine ediyor; gerektiğinde kronik ağrı merkezinde çok disiplinli değerlendirme. İlaç ikinci sırada.</dd></dl></div>
      </div>
      <h3 class="g-h3">Araştırmalar ne gösteriyor?</h3>
      <ol class="g-facts">
        <li><b>Çok bileşenli tedavi işe yarıyor, ama etkisi kendiliğinden kalıcı olmuyor</b>9 çalışmayı ve 1.119 kişiyi birleştiren 2009 tarihli meta-analizde çok bileşenli tedavi, tedavi bitiminde ağrıyı, yorgunluğu ve çökkün duygudurumu azalttı; yaşam kalitesini ve fiziksel kondisyonu iyileştirdi. Ortanca 7 aylık izlemde yalnızca kondisyondaki kazanç korunmuştu. Yazarlar kazanımları uzun dönemde koruyacak yolların geliştirilmesi gerektiğini vurguladı.</li>
        <li><b>Empati ağrıyı küçük bir ölçüde azaltabiliyor</b>28 randomize çalışmayı (6.017 kişi) inceleyen 2018 tarihli bir meta-analizde, empatiyi sınayan 7 çalışmada empatik görüşmeler ağrıyı ve kaygıyı küçük ölçüde azalttı, memnuniyeti artırdı. Ağrıda bu, 0–10'luk ölçekte yaklaşık yarım puanlık küçük bir fark demek. Çalışmalar farklı hastalıklarda yapıldı; fibromiyaljiye özgü değil.</li>
        <li><b>İnanılmamanın zararları</b>Fibromiyaljinin de aralarında bulunduğu 13 hastalıkta 151 nitel çalışmayı (11.307 kişi) inceleyen 2025 tarihli bir derlemeye göre yakınmaların küçümsenmesi ya da göz ardı edilmesi; kendinden şüphe ve utanç, sağlık çalışanlarına güvenin azalması, sağlık hizmetinden kaçınma ve tanının gecikmesiyle ilişkili bulundu. Bazı hastalar abartıyor görünmemek için belirtilerini olduğundan hafif anlattığını söyledi.</li>
        <li><b>Damgalanma güveni sarsabiliyor</b>Fibromiyaljili kişilerin deneyimlerini inceleyen 12 nitel çalışmanın 2025 tarihli sentezine göre damgalanma; belirtilerin görünmez olmasından, tanının uzun sürmesinden ve özellikle kadınlara yönelik kalıp yargılardan kaynaklanan inanmamadan doğuyor. Kişinin onurunu zedeleyebiliyor, sağlık çalışanlarına güveni sarsabiliyor ve acıyı artırabiliyor.</li>
      </ol>
      <h3 class="g-h3">Böyle bir protokol ne zaman her hastanede olacak?</h3>
      <p class="soft">Kesin bir tarih vermek mümkün değil. Ama bir ayrım önemli: protokolün kendisi aslında yazılı. Almanya 2017'de, Türkiye Fiziksel Tıp ve Rehabilitasyon Derneği 2019'da, Fransa 2025'te çok yönlü tedaviyi önerdi. Asıl mesele, bu önerinin hastanelerin günlük işleyişine dönüşmesi.</p>
      <div class="kinds">
        <div class="kind"><h3>Var olan</h3><p>Kılavuzlar ve kanıt: egzersiz temelli, eğitim ve psikolojik destekle birleşen, bir ekip tarafından yürütülen ve kişiyle birlikte planlanan tedavi.</p></div>
        <div class="kind"><h3>Uygulama için gereken</h3><p>Muayeneye yeterli süre, aynı hastayı birlikte izleyen bir ekip, programların karşılanması ve tedavi bittikten sonra takip. Bu yazı hazırlanırken Türkiye için hastanelerde bu basamakları tarif eden ulusal bir fibromiyalji bakım yolu bulunamadı.</p></div>
        <div class="kind"><h3>Son adım</h3><p>Fransa'nın 2025 önerisi yalnızca neyin işe yaradığını değil, bakımın nasıl örgütleneceğini de tarif ediyor: aile hekiminin koordinasyonu, uzman eşliğinde fiziksel aktivite ve gerektiğinde kronik ağrı merkezi. Önerinin uygulamaya dönüşmesi yönünde atılmış en yeni adımlardan biri.</p></div>
      </div>
      <div class="callout">
        <p><b>Bugünden yapabilecekleriniz:</b> Tanıyı ve ağrının neden sürdüğünü hekiminizle açıkça konuşun; sorularınızı not alarak gidin. Egzersizi bir kür değil, alışkanlık olarak düşünün: çok bileşenli tedavi araştırmalarında tedavi bittikten sonra en uzun süren kazanç kondisyondaki iyileşmeydi. Fizyoterapi ve psikolojik destek seçeneklerini hekiminize sorun; uyku ve stres de tedavinin parçasıdır (<a href="uyku.html">iyi uyku</a>, <a href="gorunmez-canta.html">Görünmez Çanta</a>). Kötü günlerde kendinize karşı da anlayışlı olun: bırakmak yerine azaltın.</p>
      </div>
    </div>
  </section>
  <section id="egzersizler">
    <div class="wrap">
      <p class="eyebrow">Evde egzersiz</p>
      <h2>Az ve yavaş başlayan altı egzersiz</h2>
      <p class="soft">Kendinizi iyi hissettiğiniz bir saati seçin ve hareketleri ağrıyı belirgin artırmayacak bir tempoda yapın. Güçlendirme hareketlerini haftada 2–3 gün, yürüyüşü mümkünse her gün yapın.</p>
      {ex_grid(["walk", "fb_sts", "fb_row", "fb_bridge", "fb_cat", "fb_side"])}
    </div>
  </section>
  <section id="videolar">
    <div class="wrap">
      <p class="eyebrow">Video</p>
      <h2>Tai chi'ye başlangıç</h2>
      <p class="soft">Hekim ve tai chi eğitmeni Dr. Paul Lam'in YouTube kanalından. Video İngilizcedir; oynatıcıda Ayarlar → Altyazılar → Otomatik çevir → Türkçe seçebilirsiniz.</p>
      <div class="vids">
        <div class="vid">
          {vbox("tAOuEpa01j4", "Tai chi başlangıç videosunu oynat", "Tai Chi for Arthritis | Dr Paul Lam | Free Lesson and Introduction")}
          <h3>Eklem dostu tai chi dersi</h3>
          <p>Yavaş ve akıcı hareketlerle tai chi'ye giriş.</p>
        </div>
      </div>
      <p class="meta">Video Dr. Paul Lam'e aittir.</p>
    </div>
  </section>
  <section id="akupunktur">
    <div class="wrap">
      <h2>Akupunktur: araştırmalar ve klinik gözlemim</h2>
      <p class="soft">Dokuz çalışmayı (395 kişi) inceleyen Cochrane derlemesindeki 58 kişilik bir çalışmada, ilaç ve egzersizden oluşan standart tedaviye eklenen akupunktur ağrıyı 0–10'luk ölçekte yaklaşık 3 puan azalttı (orta düzey kanıt). İğnelerden hafif elektrik verilen akupunktur, sahte uygulamaya göre de ağrıyı bir miktar azalttı; elle yapılan akupunkturda bu fark görülmedi. Etki yaklaşık bir ay sürdü, altıncı ayda korunmadı. Kanıt düzeyi düşük–orta; yan etkiler hafif ve kısa süreliydi.</p>
      {OBS("Kendi klinik gözlemimde akupunkturun fibromiyaljide çok etkili olduğunu gördüm.")}
      <div class="callout">
        <p>{ACU_LAW}</p>
      </div>
    </div>
  </section>
  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(FB_FAQ)}
    </div>
  </section>
  <section id="uyari">
    <div class="wrap">
      <h2>Ne zaman hemen başvurmalı?</h2>
      <p class="soft">Şu durumlar fibromiyalji dışında bir soruna ya da acil bir duruma işaret edebilir.</p>
      <p class="soft"><strong>Hemen 112'yi arayın ya da acil servise gidin:</strong></p>
      <ul class="dots redflags">
        <li>Kendinize zarar verme düşünceleri ya da yoğun umutsuzluk</li>
        <li>İdrar ya da dışkı kontrolünde yeni sorun ya da apış arasında uyuşma (bacak belirtisi olsun olmasın)</li>
        <li>Yeni başlayan şiddetli baş ağrısı, çene ağrısı ya da görme bozukluğu</li>
      </ul>
      <p class="soft"><strong>Birkaç gün içinde bir hekime:</strong></p>
      <ul class="dots redflags">
        <li>Eklemlerde şişlik, kızarıklık ya da sıcaklık</li>
        <li>Ateş, gece terlemesi ya da nedensiz kilo kaybı</li>
        <li>Kas gücünde azalma; merdiven çıkmakta ya da kolları kaldırmakta giderek artan güçlük</li>
        <li>Yeni başlayan uyuşma ya da karıncalanma</li>
        <li>50 yaş üstünde yeni başlayan omuz ve kalça çevresinde ağrı ve tutukluk</li>
        <li>Bir saatten uzun süren sabah tutukluğu ya da ciltte döküntü</li>
      </ul>
      {CTA_CARD("Fibromiyalji ağrınız", "fibromiyalji")}
    </div>
  </section>
  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(FB_SRC)}
    </div>
  </section>
</main>'''

page("fibromiyalji.html", "Fibromiyalji",
     "Fibromiyalji nedir, nasıl tanınır, nasıl tedavi edilir? Güçlü öneri alan tek tedavi olan egzersize nasıl başlanır? 2016 tanı ölçütleri, EULAR ve NICE karşılaştırması, çok disiplinli tedavi ve hasta-hekim ilişkisi üzerine güncel literatür, kısa tarihçe, evde altı egzersiz, tai chi videosu ve uyarı işaretleri.",
     "fibromiyalji.html", NECK_CSS + FB_CY_CSS, FB_BODY, YT_JS,
     seo_title="Fibromiyalji: Belirtiler, Tedavi ve Egzersizler | İhsan Eren",
     condition="Fibromiyalji", faq_items=FB_FAQ)

# ============================================================== BAŞ DÖNMESİ (BPPV)
BP_FAQ = [
 ("Baş dönmem geçti ama yeniden başladı, normal mi?", "BPPV tekrarlayabilir. Pekin'de 1.012 hastanın geriye dönük olarak incelendiği bir çalışmada, manevralardan sonraki bir yıl içinde tekrarlama oranı yaş grubuna göre %23 ile %29 arasındaydı. Belirtiler aynıysa aynı manevra genellikle yine işe yarar. Sık tekrarlıyorsa ya da belirtiler değiştiyse yeniden değerlendirilmeniz gerekir; kılavuz tedaviden sonra bir ay içinde yeniden değerlendirme öneriyor."),
 ("Tedavi etmezsem kendiliğinden geçer mi?", "Geçebilir. Kılavuza göre BPPV hastaların yaklaşık %20'sinde bir ay içinde, %50'ye varan kısmında üç ay içinde kendiliğinden düzeliyor. Kılavuz, uygun hastalarda ilk tedavi olarak izlemeyi bir seçenek olarak kabul ediyor; ancak manevra genellikle daha hızlı rahatlama sağlar. Bu bekleme döneminde baş dönmesi, özellikle yaşlılarda düşme riskini artırabilir."),
 ("Hangi kulağımın etkilendiğini nasıl bilebilirim?", "Kesin olarak Dix-Hallpike testiyle anlaşılır. Etkilenen kulak tarafına dönerek yatınca baş dönmesi genellikle daha belirgin olur, ama bu tek başına yeterli değildir. Yanlış tarafa yapılan manevra işe yaramaz; bu yüzden ilk değerlendirmenin bir uzman tarafından yapılması önerilir."),
 ("Manevradan sonra dik oturmam ya da başımı hareket ettirmemem gerekiyor mu?", "Hayır. Kılavuz, manevradan sonra hareket kısıtlaması önermiyor; bu tür kısıtlamaların sonuca ek bir katkısı gösterilmedi."),
 ("Baş dönmesi ilacı kullanmalı mıyım?", "Genellikle hayır. Kılavuz, baş dönmesi ilaçlarının BPPV'de rutin olarak kullanılmamasını öneriyor; bu ilaçlar kristalleri yerine götürmez. Şiddetli bulantı varsa kısa süreli bir ilacın gerekip gerekmediğini ve hangisinin uygun olduğunu hekiminize sorun."),
]

BP_SRC = [
 "Dix MR, Hallpike CS. The pathology, symptomatology and diagnosis of certain common disorders of the vestibular system. Proc R Soc Med. 1952;45:341-354. Hakkında: " + ext("https://scielo.br/j/anp/a/GywH63Wv9PhP6pjdx5mT8yR/?lang=en", "Arq Neuropsiquiatr") + ".",
 "Desmond A. " + ext("https://hearinghealthmatters.org/dizzinessdepot/2017/trials-tribulations-vestibular-pioneers", "Trials and tribulations of vestibular pioneers") + ". Hearing Health & Technology Matters. 24 November 2017.",
 "Epley JM. The canalith repositioning procedure: for treatment of benign paroxysmal positional vertigo. Otolaryngol Head Neck Surg. 1992;107(3):399-404.",
 "Semont A, Freyss G, Vitte E. Curing the BPPV with a liberatory maneuver. Adv Otorhinolaryngol. 1988;42:290-293.",
 "Zhu CT, Zhao XQ, Ju Y, Wang Y, Chen MM, Cui Y. " + ext("https://www.frontiersin.org/articles/10.3389/fneur.2019.01190/full", "Clinical characteristics and risk factors for the recurrence of benign paroxysmal positional vertigo") + ". Front Neurol. 2019;10:1190.",
 "Bhattacharyya N, Gubbels SP, Schwartz SR, et al. " + ext("https://aao-hnsfjournals.onlinelibrary.wiley.com/doi/10.1177/0194599816689667", "Clinical practice guideline: benign paroxysmal positional vertigo (update)") + ". Otolaryngol Head Neck Surg. 2017;156(3 Suppl):S1-S47.",
 "Hilton MP, Pinder DK. " + ext("https://www.cochrane.org/evidence/CD003162_epley-manoeuvre-benign-paroxysmal-positional-vertigo-bppv", "The Epley (canalith repositioning) manoeuvre for benign paroxysmal positional vertigo") + ". Cochrane Database Syst Rev. 2014;(12):CD003162.",
 "Radtke A, von Brevern M, Tiel-Wilck K, et al. " + ext("https://www.neurology.org/doi/10.1212/01.WNL.0000130250.62842.C9", "Self-treatment of benign paroxysmal positional vertigo: Semont maneuver vs Epley procedure") + ". Neurology. 2004;63(1):150-152.",
 "von Brevern M, Radtke A, Lezius F, et al. " + ext("https://pubmed.ncbi.nlm.nih.gov/17135456/", "Epidemiology of benign paroxysmal positional vertigo: a population based study") + ". J Neurol Neurosurg Psychiatry. 2007;78(7):710-715.",
 "Johns Hopkins Medicine. " + ext("https://www.hopkinsmedicine.org/health/treatment-tests-and-therapies/home-epley-maneuver", "Home Epley maneuver") + ".",
]

BP_TL = [
 ("1921", "Nobel ödüllü Bárány, pozisyonla tetiklenen baş dönmesini kendi asistanında gözlemleyerek tanımladı."),
 ("1952", "Dix ve Hallpike, 100 hastayı inceledikleri çalışmada tanı testini tarif etti ve bu tabloyu ilk kez \"benign paroksismal pozisyonel vertigo\" (BPPV) olarak adlandırdı; test bugün onların adıyla anılıyor."),
 ("1988", "Semont ve arkadaşları, \"kurtarıcı\" (liberatory) adını verdikleri manevrayı yayımladı."),
 ("1992", "Epley, kanal içindeki kristalleri yerine götüren yeniden konumlandırma manevrasını yayımladı; o yıllarda bu yaklaşım sert eleştirilerle karşılandı."),
 ("2004", "Kendi kendine tedavi çalışması (Neurology): Epley manevrasını evde uygulamayı öğrenen hastaların %95'inde bir hafta içinde baş dönmesi geçti."),
 ("2014", "Cochrane derlemesi (11 çalışma, 745 hasta): beş çalışmada (273 hasta) Epley manevrasıyla baş dönmesinin tamamen geçme oranı %56, sahte manevra ya da tedavisizlikte %21."),
 ("2017", "Amerikan Kulak Burun Boğaz Akademisi kılavuzunu güncelledi: tanı için Dix-Hallpike testi, arka kanalda yeniden konumlandırma manevrası; rutin görüntüleme ve rutin baş dönmesi ilacı önerilmiyor."),
]

BP_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Hastalık rehberi</p>
    <h1>Pozisyonel baş dönmesi (BPPV)</h1>
    <p class="lede">Yatağa uzanırken, yatakta dönerken ya da yukarı bakarken birden başlayan ve genellikle bir dakikadan kısa süren dönme hissi, çoğunlukla iç kulaktaki küçük kristallerin yer değiştirmesinden kaynaklanır. İç kulak kaynaklı baş dönmesinin en sık nedenidir ve basit bir baş manevrasıyla çoğu zaman düzelir.</p>
    <p class="meta">Son güncelleme: 6 Kasım 2026</p>
  </div>
</header>
<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>%2,4</b><span>Hayatı boyunca BPPV yaşayan kişilerin oranı</span></div>
        <div class="stat"><b>%56</b><span>Epley manevrasıyla baş dönmesi tamamen geçenler; sahte manevra ya da tedavi uygulanmayanlarda %21</span></div>
        <div class="stat"><b>%95</b><span>Manevrayı kendisi uygulamayı öğrenen hastalarda bir hafta sonra iyileşme oranı</span></div>
        <div class="stat"><b>30 sn</b><span>Epley manevrasının her adımında en az bekleme süresi</span></div>
      </div>
      {g_toc([("nedir", "Nedir?"), ("tani", "Tanı ve tedavi"), ("kanal", "Hangi kanal?"), ("tarihce", "Geçmişten bugüne"), ("egzersizler", "Epley adım adım"), ("sss", "Sık sorulan sorular"), ("uyari", "Uyarı işaretleri")])}
    </div>
  </section>
  <section id="nedir">
    <div class="wrap two">
      <div>
        <h2>Nedir?</h2>
        <p class="soft">İç kulakta dengeyi algılayan, sıvıyla dolu üç yarım daire kanalı bulunur. İç kulağın başka bir bölümündeki küçük kalsiyum kristalleri yerinden koparak bu kanallardan birine, çoğunlukla arka kanala kaçabilir. Baş pozisyon değiştirdiğinde kristaller kanaldaki sıvıyı hareket ettirir ve beyin, gerçekte olmayan bir dönme algılar.</p>
        <p class="soft">Yaşla birlikte sıklaşır; baş darbesinden sonra da ortaya çıkabilir. Çoğu zaman belirgin bir neden bulunmaz.</p>
      </div>
      <div>
        <h2>Belirtiler</h2>
        <ul class="dots">
          <li>Yatağa uzanırken, yatakta dönerken ya da yataktan kalkarken başlayan dönme hissi</li>
          <li>Yukarı bakınca ya da öne eğilince tetiklenmesi</li>
          <li>Genellikle bir dakikadan kısa sürmesi</li>
          <li>Bulantı ve dengesizlik hissi</li>
          <li>İşitme kaybı ya da başka nörolojik belirti olmaması</li>
        </ul>
      </div>
    </div>
  </section>
  <section id="tani">
    <div class="wrap">
      <h2>Tanı ve tedavi</h2>
      <p class="soft">En sık görülen arka kanal tipinde tanı Dix-Hallpike testiyle konur: hekim ya da fizyoterapist başınızı belli bir açıyla çevirip sizi hızla sırtüstü yatırır ve gözlerinizde oluşan karakteristik hareketi izler. Test hangi kulağın etkilendiğini de gösterir. Amerikan Kulak Burun Boğaz Akademisi'nin kılavuzu, tanı ölçütlerini karşılayan hastalarda rutin olarak MR ya da tomografi çekilmemesini öneriyor.</p>
      <p class="soft">Tedavi, kristalleri kanaldan çıkarıp ait oldukları yere geri götüren yeniden konumlandırma manevralarıdır; en bilineni Epley manevrasıdır. 11 çalışmayı ve 745 hastayı kapsayan Cochrane derlemesinde, bu karşılaştırmayı yapan beş çalışmada (273 hasta) baş dönmesi tamamen geçenlerin oranı Epley yapılanlarda %56, sahte manevra ya da tedavi uygulanmayanlarda %21 oldu; ciddi bir yan etki görülmedi. Derlemedeki bir çalışmada (81 hasta) tek bir Epley manevrası, bir hafta boyunca günde üç kez yapılan Brandt-Daroff egzersizlerinden daha etkiliydi.</p>
      <div class="callout">
        <p>Kılavuz, baş dönmesi ilaçlarının (antihistaminikler, sakinleştiriciler) BPPV tedavisinde rutin olarak kullanılmamasını öneriyor. Bu ilaçlar kristalleri yerine götürmez, dengeyi daha da bozabilir ve özellikle yaşlılarda düşme riskini artırabilir.</p>
      </div>
    </div>
  </section>
  <section id="kanal">
    <div class="wrap">
      <h2>Hangi kanal etkilenmiş?</h2>
      <p class="soft">Kılavuza göre BPPV olgularının yaklaşık %85–95'inde kristaller arka kanaldadır; yaklaşık %5–15'inde ise yatay (yan) kanal etkilenir. Hangi kanalın etkilendiği, uygulanacak manevrayı belirler.</p>
      <div class="kinds g-cmp">
        <div class="kind"><h3>Arka kanal</h3><dl><dt>En sık</dt><dd>Dix-Hallpike testiyle tanınır; kılavuzda tanının altın standardı olarak geçer. Tedavide Epley ya da Semont gibi yeniden konumlandırma manevraları kullanılır. Bu sayfadaki Epley adımları arka kanal içindir.</dd></dl></div>
        <div class="kind"><h3>Yatay (yan) kanal</h3><dl><dt>Daha seyrek</dt><dd>Öykü BPPV ile uyumlu olduğu halde Dix-Hallpike testinde göz hareketi görülmüyorsa ya da yalnızca yatay göz hareketi görülüyorsa, sırtüstü yatarken başın hızla iki yana 90 derece çevrildiği yuvarlanma testiyle aranır. Tedavide farklı manevralar (örneğin Gufoni) kullanılır.</dd></dl></div>
      </div>
      <h3 class="g-h3">Tedavi seçenekleri: kanıtlar ne diyor?</h3>
      <div class="kinds g-cmp">
        <div class="kind"><h3>Epley manevrası</h3><dl><dt>Cochrane (2014)</dt><dd>11 çalışma, 745 hasta; beş çalışmada (273 hasta) baş dönmesi tamamen geçenler %56'ya karşı %21 (sahte manevra ya da tedavisizlik); ciddi yan etki görülmedi.</dd></dl></div>
        <div class="kind"><h3>Brandt-Daroff egzersizleri</h3><dl><dt>Cochrane (2014)</dt><dd>Derlemedeki bir çalışmada (81 hasta), tek bir Epley manevrası bir hafta boyunca günde üç kez yapılan Brandt-Daroff egzersizlerinden daha etkiliydi.</dd></dl></div>
        <div class="kind"><h3>Beklemek (izlem)</h3><dl><dt>Kılavuz (2017)</dt><dd>Kendiliğinden düzelme bir ayda yaklaşık %20, üç ayda %50'ye varan oranda. Kılavuz izlemi bir seçenek olarak görüyor; manevrayı ise güçlü biçimde öneriyor.</dd></dl></div>
        <div class="kind"><h3>Baş dönmesi ilaçları</h3><dl><dt>Kılavuz (2017)</dt><dd>Rutin kullanımı önerilmiyor; kristalleri yerine götürmez ve dengeyi bozabilir. Denge egzersizleri (vestibüler rehabilitasyon) ise bir seçenek olarak öneriliyor.</dd></dl></div>
      </div>
    </div>
  </section>
  <section id="tarihce">
    <div class="wrap">
      <p class="eyebrow">Geçmişten bugüne</p>
      <h2>İlk tanımdan Epley manevrasına</h2>
      <p class="soft">Pozisyonel baş dönmesi 20. yüzyılın başında tanımlandı; tanı testi 1950'lerde, bugün kullanılan manevralar ise 1980'lerin sonu ve 1990'ların başında ortaya çıktı.</p>
      {g_tl(BP_TL)}
    </div>
  </section>
  <section id="egzersizler">
    <div class="wrap">
      <p class="eyebrow">Evde uygulama</p>
      <h2>Sağ kulak için Epley manevrası: adım adım</h2>
      <p class="soft">Etkilenen kulak testle belirlendikten sonra manevra evde de uygulanabilir. Aşağıdaki adımlar sağ kulak içindir; sol kulakta başınızı ve gövdenizi ters yöne çevirerek aynı adımları uygulayın. Baş dönmesi olabileceği için ilk uygulamalarda yanınızda biri bulunsun. Çizimlerin sağ üst köşesindeki küçük daire, başınızın yukarıdan görünüşünü ve dönüş açısını gösterir.</p>
      {ex_grid(["ep1", "ep2", "ep3", "ep4", "ep5", "ep6"])}
      <div class="callout" style="margin-top:22px">
        <p>Kendi başına uygulamayı öğrenen 70 hastalık bir çalışmada, Epley manevrasını evde uygulayanların %95'inde bir hafta içinde baş dönmesi geçti. Boyun ya da sırt hastalığınız, damar hastalığınız ya da retina dekolmanı (retina ayrılması) öykünüz varsa manevrayı uygulamadan önce hekiminize danışın.</p>
      </div>
    </div>
  </section>
  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(BP_FAQ)}
    </div>
  </section>
  <section id="uyari">
    <div class="wrap">
      <h2>Ne zaman hemen başvurmalı?</h2>
      <p class="soft">Şu durumlarda baş dönmesi BPPV'den değil, inme (felç) gibi acil bir durumdan kaynaklanıyor olabilir.</p>
      <p class="soft"><strong>Hemen 112'yi arayın:</strong></p>
      <ul class="dots redflags">
        <li>Baş dönmesiyle birlikte konuşma bozukluğu, yüzde kayma, kol ya da bacakta güçsüzlük veya uyuşma</li>
        <li>Çift görme ya da yutma güçlüğü</li>
        <li>Ani ve çok şiddetli baş ya da boyun ağrısı</li>
        <li>Yürüyememe, ayakta duramama</li>
        <li>Baş pozisyonundan bağımsız, saatlerce ya da günlerce kesintisiz süren baş dönmesi</li>
        <li>Ani işitme kaybı</li>
      </ul>
      <p class="soft"><strong>Birkaç gün içinde bir hekime:</strong></p>
      <ul class="dots redflags">
        <li>Manevralara rağmen bir ay içinde düzelmeyen ya da sık tekrarlayan baş dönmesi</li>
        <li>Belirtilerin değişmesi ya da yeni belirtilerin eklenmesi (yukarıdaki acil belirtiler varsa hemen 112'yi arayın)</li>
      </ul>
      {CTA_CARD("Baş dönmeniz", "pozisyonel baş dönmesi (BPPV)")}
    </div>
  </section>
  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(BP_SRC)}
    </div>
  </section>
</main>'''

page("bas-donmesi.html", "Baş Dönmesi (BPPV)",
     "Yatarken, dönerken ya da yukarı bakınca başlayan kısa süreli baş dönmesi: BPPV nedir, hangi kanal etkilenir, Epley manevrası nasıl yapılır, kendiliğinden geçer mi, ne zaman acil başvurmalı? Adım adım çizimler, kanıtlar ve kısa tarihçe.",
     "bas-donmesi.html", NECK_CSS, BP_BODY, "",
     seo_title="Baş Dönmesi (BPPV): Epley Manevrası Adım Adım | İhsan Eren",
     condition="Benign paroksismal pozisyonel vertigo (BPPV)", faq_items=BP_FAQ)

# ============================================================== ANKİLOZAN SPONDİLİT
_ex2("as_chin", "chin", "Çene içe çekme", "Dik oturun ya da durun, gözleriniz karşıya baksın. Başınızı eğmeden çenenizi düz bir çizgide geriye çekin; ensenizin uzadığını hissedin. 5 saniye tutup bırakın.", "10 tekrar, günde 2 kez")
_ex2("as_thor", "thor", "Göğüs kafesini açma", "Sırtı alçak bir sandalyeye oturun, ellerinizi ensenizde birleştirin. Göğsünüzü tavana doğru kaldırarak sırtınızı sandalyenin üst kenarı üzerinden hafifçe geriye esnetin. Bu sırada derin bir nefes alın.", "10 tekrar, her gün")
_ex2("as_cat", "cat", "Kedi-deve", "Ellerinizin ve dizlerinizin üzerinde durun. Nefes verirken sırtınızı yukarı doğru yuvarlayın, nefes alırken belinizi aşağı bırakıp başınızı kaldırın. Hareketi tüm omurganızla, yavaş yapın.", "10 tekrar, her gün")
_ex2("as_press", "pressup", "Yüzüstü doğrulma", "Yüzüstü uzanın. Dirseklerinizi omuzlarınızın altına getirip göğsünüzü yavaşça yerden kaldırın, kalçanız yerde kalsın. Birkaç saniye tutup yavaşça inin. Öne eğilen duruşa karşı iyi bir egzersizdir.", "10 tekrar, her gün")
_ex2("as_bird", "birddog", "Kuş-köpek", "Ellerinizin ve dizlerinizin üzerinde, sırtınız düz durun. Bir kolunuzu öne, karşı bacağınızı arkaya uzatın; beliniz çukurlaşmasın. 5 saniye tutun, sonra taraf değiştirin.", "Her iki yana 8–10 tekrar")

AS_FAQ = [
 ("Ankilozan spondilit kalıtsal mı?", "Genetik yatkınlık önemlidir; hastaların büyük bölümünde HLA-B27 adlı doku grubu bulunur. Ancak HLA-B27 taşıyanların çoğunda hastalık gelişmez; bu test tek başına tanı koydurmaz."),
 ("Egzersiz ağrımı artırmaz mı?", "İltihaplı bel ağrısı hareketle azalır, dinlenmekle artar. Düzenli egzersiz tutukluğu azaltır, hareket açıklığını ve duruşu korur. Ağrılı ataklarda yoğunluğu azaltın ama hareketi bırakmayın."),
 ("Hangi sporları yapabilirim?", "Yüzme, su içi egzersiz, yürüyüş, bisiklet, pilates ve yoga uygun seçeneklerdir. Omurgası ileri derecede sertleşmiş kişiler düşme ve darbe riski olan sporlardan kaçınmalıdır; çünkü sertleşmiş omurga küçük darbelerle bile kırılabilir."),
 ("İlaç kullanıyorum, yine de egzersiz yapmalı mıyım?", "Evet. İlaçlar iltihabı kontrol eder; egzersiz ise hareketliliği, duruşu ve kas gücünü korur. Kılavuzlar ikisinin birlikte uygulanmasını öneriyor."),
]

AS_SRC = [
 "Ramiro S, Nikiphorou E, Sepriano A, et al. " + ext("https://ard.eular.org/article/S0003-4967(24)08620-5/fulltext", "ASAS-EULAR recommendations for the management of axial spondyloarthritis: 2022 update") + ". Ann Rheum Dis. 2023;82(1):19-34.",
 "Regnaux JP, Davergne T, Palazzo C, et al. " + ext("https://www.cochranelibrary.com/cdsr/doi/10.1002/14651858.CD011321.pub2/full", "Exercise programmes for ankylosing spondylitis") + ". Cochrane Database Syst Rev. 2019;10:CD011321.",
 "Zhao SS, Pittam B, Harrison NL, et al. " + ext("https://livrepository.liverpool.ac.uk/3081611/", "Diagnostic delay in axial spondyloarthritis: a systematic review and meta-analysis") + ". Rheumatology (Oxford). 2021;60(4):1620-1628.",
 "NHS. " + ext("https://www.nhs.uk/conditions/ankylosing-spondylitis/symptoms/", "Ankylosing spondylitis: symptoms") + ".",
 "National Axial Spondyloarthritis Society. " + ext("https://nass.co.uk/managing-my-as/exercise/", "Exercise") + ".",
]

AS_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Hastalık rehberi</p>
    <h1>Ankilozan spondilit</h1>
    <p class="lede">Genellikle 40 yaşından önce başlayan, belde ve sırtta iltihaplı ağrı ve tutukluğa yol açan romatizmal bir hastalıktır. Ağrının dinlenmekle artıp hareketle azalması en tipik özelliğidir. İlaç tedavisinin yanında düzenli egzersiz, tedavinin vazgeçilmez bir parçasıdır.</p>
    <p class="meta">Son güncelleme: 9 Kasım 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>18–40</b><span>Hastalığın genellikle başladığı yaş aralığı</span></div>
        <div class="stat"><b>3 ay</b><span>Aksiyel spondiloartritten şüphelenmek için bel ağrısının en az sürmesi gereken süre; başlangıç yaşı 45'in altında</span></div>
        <div class="stat"><b>6,7 yıl</b><span>Belirtilerin başlamasından tanıya kadar geçen ortalama süre</span></div>
        <div class="stat"><b>14</b><span>Egzersiz programlarını inceleyen Cochrane derlemesindeki çalışma sayısı (1.579 hasta)</span></div>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap two">
      <div>
        <h2>Nedir?</h2>
        <p class="soft">Ankilozan spondilit; omurgayı ve omurganın leğen kemiğiyle birleştiği sakroiliak eklemleri tutan iltihaplı bir romatizmal hastalıktır. Bugün aksiyel spondiloartrit adı verilen daha geniş bir grubun parçası olarak ele alınıyor. İltihap uzun süre kontrol altına alınmazsa omurgada yeni kemik oluşumu ve kalıcı hareket kısıtlılığı gelişebilir.</p>
        <p class="soft">Belirtiler sinsi başladığı ve sıradan bel ağrısıyla karıştırıldığı için tanı çoğu zaman yıllarca gecikir. Erken tanı ve tedavi, hareketliliği korumak için önemlidir.</p>
      </div>
      <div>
        <h2>İltihaplı bel ağrısını nasıl tanırsınız?</h2>
        <ul class="dots">
          <li>40 yaşından önce, sinsi başlayan ve 3 aydan uzun süren bel ağrısı</li>
          <li>Dinlenmekle geçmeyen, hareketle azalan ağrı</li>
          <li>Geceleri, özellikle sabaha karşı uyandıran, kalkıp hareket edince hafifleyen ağrı</li>
          <li>Sabahları yarım saatten uzun süren tutukluk</li>
          <li>Kalçalarda sırayla yer değiştiren ağrı</li>
          <li>Topukta, aşil kirişinde ya da göğüs kafesinde ağrı; gözde kızarıklık ve ağrı</li>
        </ul>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap">
      <h2>Tedavi: ilaç ve egzersiz birlikte</h2>
      <p class="soft">Uluslararası Spondiloartrit Değerlendirme Derneği (ASAS) ile EULAR'ın 2022'de güncellenen önerilerine göre tedavinin temeli; hastalık hakkında bilgilendirme, düzenli egzersiz, sigarayı bırakma ve gerektiğinde fizyoterapidir. İlaç tedavisinde ilk basamak iltihap giderici ağrı kesicilerdir. Hastalık aktif kalmaya devam ederse romatoloji uzmanı biyolojik ilaçlar ya da JAK inhibitörleri gibi ileri tedavileri planlar. Uzun süreli kortizon tedavisi, omurga tutulumunda önerilmiyor.</p>
      <p class="soft">14 çalışmayı ve 1.579 hastayı kapsayan 2019 tarihli Cochrane derlemesinde, çoğunlukla ilaç tedavisine eklenen ve ortanca (medyan) 12 hafta süren egzersiz programları, hiç egzersiz yapmamaya göre günlük işlevi biraz iyileştirdi ve hastaların değerlendirdiği hastalık aktivitesini biraz azalttı. Ağrı da azalabildi: 10 üzerinden 6,2 puan olan ağrı, egzersiz yapanlarda yaklaşık 2 puan daha düşüktü. Olağan tedavisini zaten alan hastalarda ise egzersiz programlarının işlev ve ağrı üzerine ek etkisi muhtemelen çok azdı ya da hiç yoktu; ölçülen farklar klinik açıdan önemli bulunmadı.</p>
      <div class="callout">
        <p>Sigara, hastalığın daha aktif seyretmesi ve omurgada yeni kemik oluşumunun hızlanmasıyla ilişkili; sigarayı bırakmak tedavinin bir parçasıdır.</p>
      </div>
      <ul class="tx" style="margin-top:22px">
        <li><b>Düzenli egzersiz</b><span>Esneklik, duruş, güçlendirme ve aerobik egzersizler. Su içi egzersiz de iyi bir seçenektir.</span></li>
        <li><b>Fizyoterapi</b><span>Denetimli ve kişiye özel programlar, özellikle hareket kısıtlılığı başladıysa faydalıdır.</span></li>
        <li><b>Duruş ve nefes</b><span>Gün içinde dik durmaya dikkat etmek ve derin nefes egzersizleri, göğüs kafesinin esnekliğini korumaya yardım eder.</span></li>
        <li><b>İlaç tedavisi</b><span>İltihap giderici ağrı kesiciler ve gerektiğinde romatoloji uzmanının planladığı ileri tedaviler.</span></li>
        <li><b>Göz ve eşlik eden sorunlar</b><span>Gözde kızarıklık ve ağrı gibi belirtilerde hızlı başvuru, kalıcı hasarı önler.</span></li>
      </ul>
    </div>
  </section>

  <section id="egzersizler">
    <div class="wrap">
      <p class="eyebrow">Evde egzersiz</p>
      <h2>Duruş ve esneklik için altı egzersiz</h2>
      <p class="soft">Çalışmalardaki programlar çoğunlukla güçlendirme, esneklik, germe ve nefes egzersizlerinden oluşuyordu. Bu egzersizleri her gün, tercihen sabah tutukluğunu çözmek için sıcak bir duştan sonra yapın. Hareketleri tüm açıklıkta, yavaş ve nefesinizi tutmadan yapın.</p>
      {ex_grid(["wallpost", "as_chin", "as_thor", "as_cat", "as_press", "as_bird"])}
    </div>
  </section>

  <section>
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(AS_FAQ)}
    </div>
  </section>

  <section>
    <div class="wrap">
      <h2>Ne zaman hemen başvurmalı?</h2>
      <p class="soft">Şu durumlarda beklemeden bir hekime başvurun:</p>
      <ul class="dots redflags">
        <li>Gözde kızarıklık, ağrı, ışığa hassasiyet ya da bulanık görme (aynı gün göz hekimine)</li>
        <li>Küçük bir düşme ya da darbeden sonra yeni başlayan, şiddetli sırt ya da boyun ağrısı</li>
        <li>Kol ya da bacaklarda uyuşma, güç kaybı; idrar ya da dışkı kontrolünde sorun</li>
        <li>Ateş ya da nedensiz kilo kaybı</li>
        <li>Göğüs ağrısı ve nefes darlığı (<strong>112</strong>)</li>
      </ul>
      {CTA_CARD("Bel ve sırt tutukluğunuz", "ankilozan spondilit")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(AS_SRC)}
    </div>
  </section>
</main>'''

page("ankilozan-spondilit.html", "Ankilozan Spondilit",
     "Dinlenmekle artan, hareketle azalan bel ağrısı: ankilozan spondilit nedir, nasıl anlaşılır ve tedavi edilir? Kılavuz önerileri, evde altı duruş ve esneklik egzersizi.",
     "ankilozan-spondilit.html", NECK_CSS, AS_BODY, "",
     seo_title="Ankilozan Spondilit: Belirtiler, Tedavi ve Egzersizler | İhsan Eren",
     condition="Ankilozan spondilit", faq_items=AS_FAQ)
