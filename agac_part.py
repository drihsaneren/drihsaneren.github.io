# Bilgi köşesi: "Ağrı ağacı" (bel ve boyun). Hastalık rehberi sayısı AGR listesinden, çağrıldığı anda hesaplanır.
# agac_html() HUB_BODY içinde region_filter() ile kartlar arasında çağrılır; AGAC_CSS ve AGAC_JS bilgi.html'e eklenir.

AGAC_TREES = [
    ("bel", "Bel ve sırt", "bel-agrisi.html#uyari",
     "<b>Beklemeyin:</b> idrar ya da dışkı kontrolünde değişiklik, kasık ve makatta uyuşma ya da iki bacakta birden güçsüzlük veya uyuşma varsa hemen acil servise gidin; karın ağrısıyla birlikte ani başlayan çok şiddetli bel ağrısında 112'yi arayın. Tek bacakta giderek artan güçsüzlük, ateş ya da kanser öyküsüyle birlikte ağrı varsa beklemeden bir hekime başvurun.",
     [
         ("Belin kendisi: mekanik ağrı",
          "Bel ağrılarının çoğunun altında ciddi bir hastalık yoktur ve yeni başlayan ağrının çoğu birkaç haftada belirgin şekilde azalır. Ağrının yeri ipucu verir: belin en altında bir yanda saplanan ağrı sakroiliak eklemi, kuyruk sokumunda oturunca artan ağrı kuyruk sokumunun kendisini düşündürür.",
          [("bel-agrisi.html", "Bel ağrısı"), ("sakroiliak-eklem-agrisi.html", "Sakroiliak eklem ağrısı"), ("kuyruk-sokumu-agrisi.html", "Kuyruk sokumu ağrısı")]),
         ("Bacağa yayılan ağrı: sinir ve kanal",
          "Ağrı dizin altına iniyor, uyuşma ya da karıncalanma eşlik ediyorsa sinir kökünün tahrişi akla gelir. Yürüyünce artıp oturunca ya da öne eğilince rahatlayan bacak ağrısı dar kanalı, kalçada oturunca artan ağrı piriformis sendromunu düşündürür.",
          [("bel-fitigi.html", "Bel fıtığı ve siyatik"), ("dar-kanal.html", "Dar kanal (spinal stenoz)"), ("piriformis-sendromu.html", "Piriformis sendromu"), ("bel-fitigi-ameliyati-sonrasi.html", "Bel fıtığı ameliyatı sonrası")]),
         ("Omurganın yapısı ve kemik",
          "Kayma, eğrilik ya da kamburluk filmde görülür; ama görüntüdeki her bulgu ağrının nedeni değildir, bulguya yakınmalar ve muayeneyle birlikte bakılır. Kemik erimesi olan birinde hafif bir zorlanmadan sonra başlayan ani sırt ağrısı omurga kırığını düşündürür.",
          [("bel-kaymasi.html", "Bel kayması"), ("skolyoz.html", "Skolyoz"), ("kambur-durus.html", "Kambur duruş (kifoz)"), ("omurga-kirigi.html", "Kemik erimesine bağlı omurga kırığı")]),
         ("İltihaplı bel ağrısı",
          "Genç yaşta (çoğunlukla 40 yaşından önce) sinsice başlama, üç aydan uzun sürme, dinlenmekle geçmeyip hareketle azalma, sabaha karşı uyandırma ve sabah tutukluğu: bu özelliklerin çoğunu taşıyan bel ağrısı romatizmal bir nedeni düşündürür; hekim değerlendirmesi gerekir.",
          [("ankilozan-spondilit.html", "Ankilozan spondilit")]),
         ("Sırt ve göğüs kafesi",
          "Kürek kemikleri arasındaki ya da kaburgalardaki ağrı çoğunlukla kas, eklem ya da darbe kaynaklıdır. Göğüste sıkışma, nefes darlığı ya da terleme eşlik ediyorsa, ya da ağrı aniden yırtılır gibi başladıysa beklemeden 112'yi arayın.",
          [("kurek-kemigi-arasi-agri.html", "Kürek kemiği arası ağrı"), ("kaburga-kirigi.html", "Kaburga kırığı ve morarması"), ("miyofasiyal-agri.html", "Kas düğümleri ve miyofasiyal ağrı", "Kas ağrısı")]),
         ("Gebelik",
          "Gebelikte bel ve leğen kuşağı ağrısı sıktır; egzersiz çoğu gebede güvenle sürdürülebilir ve ağrının şiddetini azaltabilir. Kanama, sıvı gelmesi ya da düzenli kasılmalarda egzersizi bırakıp beklemeden hekiminize ya da acil servise başvurun.",
          [("gebelikte-bel-agrisi.html", "Gebelikte bel ve leğen ağrısı")]),
         ("Stres ve sinir sistemi",
          "Uzun süren ağrıda sinir sistemi daha hassas hâle gelebilir; stres, uykusuzluk ve korku ağrıyı besleyebilir. Bu dal diğerlerinin yerine geçmez, onlarla birlikte yürür.",
          [("stres-boyun-bel.html", "Stres, boyun ve bel ağrısı"), ("gorunmez-canta.html", "Görünmez Çanta", "Kendine iyi bak"), ("agriyi-anlamak.html", "Ağrıyı anlamak", "Kendine iyi bak"), ("fibromiyalji.html", "Fibromiyalji", "Yaygın ağrı")]),
     ]),
    ("boyun", "Boyun, baş ve çene", "boyun-agrisi.html#uyari",
     "<b>Beklemeyin:</b> ani başlayan, hayatınızın en şiddetli baş ağrısında, ateşle birlikte ense sertliğinde, yüzde kaymada, bir kolda ya da bacakta ani güçsüzlükte, ani görme kaybında ya da çift görmede, ani baş dönmesiyle birlikte dengesizlikte ya da konuşma ve yutma güçlüğünde 112'yi arayın. Kollarda ya da bacaklarda giderek artan güç kaybı, ellerde beceriksizlik ya da yürürken dengesizlik varsa beklemeden bir hekime başvurun.",
     [
         ("Kas, eklem ve duruş",
          "Boyun ağrısı çoğunlukla kas ve eklem kaynaklıdır ve zararsızdır. Sabah aniden gelen tutulmada kas spazmı çoğu zaman birkaç günde, genellikle bir hafta içinde gevşer; röntgendeki düzleşme ise ağrısı olmayanlarda da sık görülür.",
          [("boyun-agrisi.html", "Boyun ağrısı"), ("boyun-tutulmasi.html", "Boyun tutulması"), ("boyun-duzlesmesi.html", "Boyun düzleşmesi"), ("miyofasiyal-agri.html", "Kas düğümleri ve miyofasiyal ağrı", "Kas ağrısı")]),
         ("Kola yayılan ağrı: sinir sıkışması",
          "Ağrı kola ve ele iniyor, uyuşma, karıncalanma ya da güçsüzlük eşlik ediyorsa sinir kökünün sıkışması akla gelir. Ellerde beceriksizlik ve yürürken dengesizlik omurilik basısının işareti olabilir; beklemeden değerlendirilmelidir.",
          [("boyun-fitigi.html", "Boyun fıtığı ve sinir sıkışması"), ("boyunda-omurilik-basisi.html", "Boyunda omurilik basısı")]),
         ("Baş ağrısı ve baş dönmesi",
          "Başı bir bant gibi saran, iki yanlı, sıkıştırıcı ağrı gerilim tipi baş ağrısını; boyun hareketleriyle tetiklenen tek yanlı ağrı boyun kaynaklı baş ağrısını düşündürür. Yatarken, yatakta dönerken ya da başı yukarı kaldırırken başlayan, genellikle bir dakikadan kısa süren dönme hissi çoğunlukla iç kulaktan kaynaklanır.",
          [("bas-agrisi.html", "Gerilim tipi ve boyun kaynaklı baş ağrısı"), ("bas-donmesi.html", "Baş dönmesi (BPPV)")]),
         ("Çene",
          "Diş sıkma ve gıcırdatma çene kaslarını, çene eklemini ve boynu birlikte yorabilir. Çene ağrısı, klik sesi ya da ağzı açmada kısıtlılık çene eklemi dalına gider.",
          [("dis-sikma.html", "Diş sıkma ve gıcırdatma"), ("cene-eklemi.html", "Çene eklemi rahatsızlıkları")]),
         ("Kaza ve darbe",
          "Kaza, düşme ya da darbeden sonra başlayan boyun ağrısı ve baş ağrısı önce ciddi bir yaralanma açısından değerlendirilir; ardından kademeli olarak harekete dönmek iyileşmeyi destekler.",
          [("boyun-incinmesi.html", "Boyun incinmesi (whiplash)"), ("beyin-sarsintisi.html", "Beyin sarsıntısı")]),
         ("Bebeklik",
          "Bebeğin başı hep bir yana eğik, yüzü diğer yana dönükse çoğunlukla doğumsal kas tortikolisidir. Bir fizyoterapistin gösterdiği düzenli germeler, doğru taşıma ve oyunla çoğu bebek boynunu tam olarak hareket ettirebilir hâle gelir. Eğiklik geç başladıysa ya da ateş gibi başka belirtiler eşlik ediyorsa hekim değerlendirmesi gerekir.",
          [("bebeklerde-tortikolis.html", "Bebeklerde tortikolis")]),
         ("Stres ve sinir sistemi",
          "Stres ense ve omuz kaslarını gerer; diş sıkmayı ve baş ağrısını artırabilir. Her yere yayılan ağrıya yorgunluk ve uyku sorunu da eşlik ediyorsa fibromiyalji de düşünülür.",
          [("stres-boyun-bel.html", "Stres, boyun ve bel ağrısı"), ("gorunmez-canta.html", "Görünmez Çanta", "Kendine iyi bak"), ("stres.html", "Stresli anlarda ne yapabilirsiniz?", "Kendine iyi bak"), ("fibromiyalji.html", "Fibromiyalji", "Yaygın ağrı")]),
     ]),
    ("omuz", "Omuz, kol ve el", "rotator-manset-yirtigi.html#uyari",
     "<b>Beklemeyin:</b> omuz ya da kol ağrısına göğüs ağrısı, nefes darlığı ya da terleme eşlik ediyorsa ya da kolda veya yüzde ani güç kaybı, uyuşma ya da konuşma bozukluğu varsa 112'yi arayın. Düşme ya da darbeden sonra eklemde şekil bozukluğu, elde soğukluk ya da solukluk, kolda ya da elde yeni başlayan uyuşma veya güçsüzlük varsa ya da alçı veya atel içinde ağrı, uyuşma ya da morarma artıyorsa acil servise gidin. Darbeden sonra kolunuzu kaldıramıyorsanız, düşmeden sonra bilekte ya da dirsekte şekil bozukluğu olmasa da şişlik ve şiddetli ağrı varsa ya da bir eklemde birden başlayan kızarıklık, sıcaklık ve şişlik varsa (özellikle ateş ya da halsizlik eşlik ediyorsa) aynı gün, gerekirse acil serviste değerlendirilmelisiniz. Dinlenmekle geçmeyen, geceleri uyandıran ağrı, nedensiz kilo kaybı ya da kanser öyküsüyle birlikte yeni başlayan ağrı varsa beklemeden bir hekime başvurun.",
     [
         ("Kolu kaldırınca ağrı: omzun kirişleri",
          "Kolu yana ya da yukarı kaldırırken omzun dış yüzünde, bazen dirseğe kadar yayılan ağrı çoğunlukla omzu çeviren kasların kirişlerinden kaynaklanır; tedavinin temeli egzersizdir. Yaşla birlikte ortaya çıkan kiriş yırtıklarının birçoğu hiç şikâyete yol açmaz. Birdenbire başlayan, geceleri uyutmayan şiddetli ağrıda kirişte kireç birikmesi akla gelir; tanı muayene ve röntgenle konduğu için böyle bir ağrıda hekime başvurun. Ağrı çok yoğun olabilir, ama çoğu kireç zamanla kendiliğinden kaybolur.",
          [("omuz-sikismasi.html", "Omuz sıkışması"), ("rotator-manset-yirtigi.html", "Rotator manşet yırtığı"), ("omuzda-kirec-birikmesi.html", "Omuzda kireç birikmesi")]),
         ("Omuz kilitleniyor: tutukluk",
          "Omuz önce ağrıyıp sonra giderek kilitleniyorsa ve hem siz kaldırdığınızda hem de başkası kaldırdığında aynı şekilde kısıtlıysa donuk omuz akla gelir; çoğu zaman zamanla düzelir, ama bu aylar, hatta yıllar sürebilir ve bazı kişilerde bir miktar kısıtlılık kalabilir. Genellikle 50 yaşından sonra başlayan, hareketle artan ağrı ve eklemden gelen takılma ya da sürtünme sesleri omuz kireçlenmesini (eklem kıkırdağının incelmesi; kirişteki kireç birikmesiyle aynı şey değildir) düşündürür.",
          [("donuk-omuz.html", "Donuk omuz"), ("omuz-kireclenmesi.html", "Omuz kireçlenmesi")]),
         ("Düşme, darbe ve çıkık",
          "Omzun ya da elin üzerine düşmek köprücük kemiğini kırabilir ya da omuz ucundaki küçük eklemin bağlarını zorlayabilir; bunların çoğu ameliyatsız, askı ve egzersizle iyileşir. Kol kemiğinin başı yuvasından çıktıysa (omuz çıkığı) omuz yerine oturtulduktan sonra yeniden çıkma eğilimi gösterebilir; egzersizler gücü ve hareketi geri kazandırmanın temelidir.",
          [("omuz-cikigi.html", "Omuz çıkığı"), ("koprucuk-kemigi-kirigi.html", "Köprücük kemiği kırığı"), ("omuz-ucu-yaralanmasi.html", "Omuz ucu (AC eklem) yaralanması")]),
         ("Dirsek",
          "Dirseğin dış yüzünde, kavramakla ve bileği kaldırmakla artan ağrı tenisçi dirseğini; iç yanındaki kemik çıkıntısında, eliyle tekrarlı ve kuvvetli iş yapanlarda görülen ağrı golfçü dirseğini düşündürür. Adlarına rağmen bu kişilerin çoğu tenis ya da golf oynamaz. Serçe parmakta ve yüzük parmağının yarısında uyuşma ya da karıncalanma, dirseğin iç yanından geçen sinirin etkilendiğini gösterebilir. Dirseğin ucunda yumuşak bir şişlik dirsek bursitini düşündürür; kızarıklık ve sıcaklık artıyorsa aynı gün hekime başvurun.",
          [("tenisci-dirsegi.html", "Tenisçi dirseği"), ("golfcu-dirsegi.html", "Golfçü dirseği"), ("kubital-tunel-sendromu.html", "Kübital tünel sendromu"), ("dirsek-bursiti.html", "Dirsek bursiti")]),
         ("El bileği",
          "Başparmak, işaret ve orta parmakta, özellikle geceleri artan uyuşma karpal tünel sendromunu; kavanoz açarken ya da bebeği kucağa alırken bileğin başparmak tarafında artan ağrı De Quervain'i düşündürür. Bilekte beliren, içi sıvı dolu yumuşak şişlik (ganglion kisti) zararsızdır ve çoğu zaman kendiliğinden kaybolur; şişlik büyüyorsa ya da sert ve yerinden oynamıyorsa hekime başvurun. Kırıktan sonra alçı çıkınca bilekteki tutukluk ve güçsüzlük olağandır; hareket ve güç düzenli egzersizle geri gelir. Bileğinizi ve parmaklarınızı birden kaldıramaz olduysanız (düşük el) inme olmadığından emin olmak için beklemeden acil servise gidin; yüzde kayma ya da konuşma bozukluğu varsa 112'yi arayın.",
          [("karpal-tunel-sendromu.html", "Karpal tünel sendromu"), ("de-quervain.html", "De Quervain"), ("ganglion-kisti.html", "Ganglion kisti"), ("el-bilegi-kirigi.html", "El bileği kırığı sonrası"), ("dusuk-el.html", "Düşük el")]),
         ("Parmaklar",
          "Parmak bükülü kalıp açarken “tık” diye atıyorsa tetik parmak; avuçta sert bir kordonla yüzük ya da serçe parmak avuca doğru bükülüp tam düzelmiyorsa Dupuytren kontraktürü akla gelir. Parmak ucuna darbeden sonra uç eklem aşağı düşük kalıyor ve kendiniz düzeltemiyorsanız çekiç parmak olabilir; röntgen gerektiği için kısa sürede hekime başvurun. Tedavisinde parmak ucu haftalarca atelle düz tutulur. Parmak eklemlerinde sert boğumlar ve kavramada zorluk, özellikle 50 yaşından sonra el kireçlenmesini düşündürür.",
          [("tetik-parmak.html", "Tetik parmak"), ("dupuytren-kontrakturu.html", "Dupuytren kontraktürü"), ("cekic-parmak.html", "Çekiç parmak (mallet finger)"), ("el-kireclenmesi.html", "El ve parmak kireçlenmesi")]),
         ("Boyundan kola yayılan ağrı",
          "Boyundan kola ve ele inen ağrı, uyuşma, karıncalanma ya da güçsüzlük omuzdan değil, boyundaki sinir kökünün sıkışmasından kaynaklanıyor olabilir. Daha seyrek olarak sinirler ya da damarlar köprücük kemiğinin altındaki dar geçitte sıkışır (torasik çıkış sendromu); kolda birden şişme ve morarma olursa acil servise gidin. Boyun ağacına da bakın.",
          [("torasik-cikis-sendromu.html", "Torasik çıkış sendromu"), ("boyun-fitigi.html", "Boyun fıtığı ve sinir sıkışması", "Boyun"), ("boyun-agrisi.html", "Boyun ağrısı", "Boyun")]),
     ]),
    ("diz", "Kalça ve diz", "menisku-yirtigi.html#uyari",
     "<b>Beklemeyin:</b> düştükten sonra kalça ya da kasık ağrısıyla birlikte bacağınıza yük veremiyorsanız ya da bacağınızda kısalma veya dışa dönme varsa hareket etmeden 112'yi arayın; yürüyebiliyor olsanız bile düşmeden sonra geçmeyen kalça ya da kasık ağrısında acil servise gidin. Yaralanmadan sonra dizde ya da diz kapağında gözle görülür şekil bozukluğu varsa ya da ayakta uyuşma, soğukluk, solukluk veya renk değişikliği varsa 112'yi arayın ya da acil servise gidin. Kalçada ateş ya da titremeyle birlikte ani, şiddetli ağrı varsa ya da kasık ağrısıyla birlikte testiste ani ağrı veya şişlik varsa hemen acil servise gidin. Baldırda şişlik, ağrı ve kızarıklık pıhtı belirtisi olabilir: aynı gün, gerekirse acil serviste değerlendirilmelisiniz; buna nefes darlığı ya da göğüs ağrısı eklenirse 112'yi arayın. Dizde birden başlayan kızarıklık, sıcaklık ve belirgin şişlik varsa (ateş olsun ya da olmasın), bir diz yaralanmasından sonra dizinizin üzerine hiç basamıyorsanız ya da diziniz kilitlenip açılmıyorsa aynı gün, gerekirse acil serviste değerlendirilmelisiniz. Dinlenmekle geçmeyen, geceleri uyandıran ağrı, nedensiz kilo kaybı, kemik üzerinde sert bir şişlik ya da kanser öyküsü varsa beklemeden bir hekime başvurun.",
     [
         ("Kalça eklemi: kasıkta ağrı",
          "Kalça ekleminden kaynaklanan ağrı çoğunlukla kasıkta hissedilir. Çorap giymeyi, ayakkabı bağlamayı ve arabaya binmeyi zorlaştıran ağrı ve tutukluk kalça kireçlenmesini düşündürür. Hareketle artan kasık ağrısı, uyluk kemiğinin başının ya da yuvasının farklı şekli yüzünden kalçanın düzgün kayamadığı kalça sıkışmasından da kaynaklanabilir; bu kemik şekli ağrısı olmayan pek çok kişide de görülür.",
          [("kalca-kireclenmesi.html", "Kalça kireçlenmesi"), ("kalca-sikismasi.html", "Kalça sıkışması (FAI)")]),
         ("Kalçanın yanı ve uyluk: kas ve kirişler",
          "Kalçanın dış yanında, yan yatınca, merdiven çıkarken ve uzun yürüyünce artan ağrı çoğunlukla kalçanın yan kaslarının kirişlerinden kaynaklanır; bir çalışmada eğitim ve egzersiz, hem kortizon iğnesinden hem de beklemekten daha iyi sonuç verdi. Sporda ani bir yön değiştirme, tekme ya da sprint sırasında kasıkta veya uyluğun arkasında başlayan keskin ağrı kas zorlanmasını düşündürür. Uyluğun ön-dış yüzünde, güç kaybı olmadan yanma ve uyuşma varsa derinin siniri sıkışmış olabilir (meralgia parestetika).",
          [("kalca-yan-agrisi.html", "Kalça yan ağrısı"), ("kasik-zorlanmasi.html", "Kasık zorlanması"), ("arka-uyluk-zorlanmasi.html", "Arka uyluk zorlanması"), ("uylukta-uyusma.html", "Uylukta uyuşma ve yanma")]),
         ("Diz kireçlenmesi ve dizin arkası",
          "Özellikle 45 yaşından sonra merdivende, çömelirken ve uzun yürüyüşlerde artan diz ağrısı kireçlenmeyi düşündürür; doğru egzersiz ve kilo kontrolüyle ağrı belirgin şekilde azalabilir. Dizin arkasındaki şişlik sıklıkla Baker kistidir; yetişkinlerde çoğu zaman kireçlenme ya da menisküs yırtığı gibi dizdeki başka bir sorunun sonucudur. Ne olduğunu bilmediğiniz bir şişlikte hekime başvurun. Kist baldırda ani şişlik ve ağrı yaparsa bacaktaki pıhtıyla karışabileceği için hemen değerlendirilmelidir.",
          [("diz-kireclenmesi.html", "Diz kireçlenmesi"), ("baker-kisti.html", "Baker kisti")]),
         ("Burkulma ve diz içi yaralanmalar",
          "Sporda ani duruş, yön değiştirme ya da sıçrayıp yere inme sırasında dizin burkulması, ardından hızla gelişen şişlik ve dizde güvensizlik hissi ön çapraz bağ yaralanmasını düşündürür. Eklem çizgisi boyunca ağrı, çömelirken ve dönerken artan ağrı ve takılma menisküs yırtığını akla getirir; orta yaştan sonraki menisküs yırtıklarının çoğu yıpranmaya bağlıdır. Diz kapağı çoğu zaman dışa doğru çıkar ve kendiliğinden yerine döner; yine de bir hekimin muayenesi gerekir.",
          [("on-capraz-bag.html", "Ön çapraz bağ yaralanması"), ("menisku-yirtigi.html", "Menisküs yırtığı"), ("diz-kapagi-cikigi.html", "Diz kapağı çıkığı")]),
         ("Dizin önü ve kirişler: aşırı yük",
          "Özellikle gençlerde ve sporcularda, diz kapağının çevresinde, çömelirken ve merdiven inerken artan ağrı diz önü ağrısını; diz kapağının hemen altındaki kirişte, sıçrama gerektiren sporlarla artan ağrı atlet dizini; koşarken dizin dış yanında, çoğu zaman her koşuda yaklaşık aynı sürede ya da mesafede başlayıp durunca hafifleyen ağrı koşucu dizini düşündürür. Üçünde de yükü ayarlamak ve kademeli güçlendirme egzersizleri tedavinin merkezindedir. Diz kapağının tam önünde, derinin hemen altındaki yumuşak şişlik ise kesecik iltihabını (bursit) düşündürür; kızarık, sıcak ya da ateşle birlikteyse aynı gün hekime başvurun.",
          [("diz-onu-agrisi.html", "Diz önü ağrısı"), ("atlet-dizi.html", "Atlet dizi"), ("kosucu-dizi.html", "Koşucu dizi"), ("diz-bursiti.html", "Diz kapağı bursiti")]),
         ("Çocuk ve gençler",
          "Büyüme atağındaki aktif çocuklarda dizin hemen altındaki çıkıntıda sporla artan ağrı Osgood-Schlatter'ı düşündürür; çoğu çocukta büyüme tamamlanınca geçer, ama bir kısmında diz ağrısı yıllarca sürebilir. Akşamları ya da gece gelen, iki bacakta birden hissedilen, sabah iz bırakmayan ve çocuğun gündüz koşup oynamasını engellemeyen bacak ağrısı (büyüme ağrısı) ciddi bir hastalığın işareti değildir. Ağrı hep aynı bacakta ya da bir eklemdeyse, çocuğu her gece uyandırıyorsa ya da şişlik, kızarıklık veya ateş eşlik ediyorsa hekime başvurun. Topallama ya da yürüyememeyle birlikte diz veya kalça ağrısı ise aynı gün değerlendirilmelidir; ağrı kalçadan kaynaklanıyor olabilir.",
          [("osgood-schlatter.html", "Osgood-Schlatter"), ("buyume-agrilari.html", "Çocuklarda büyüme ağrıları")]),
     ]),
    ("ayak", "Ayak ve ayak bileği", "ayak-bilegi-burkulmasi.html#uyari",
     "<b>Beklemeyin:</b> yaralanmadan sonra ayak bileğinde şekil bozukluğu varsa, ayakta aniden başlayan uyuşma, soğukluk, solukluk ya da renk değişikliği varsa, yaralandıktan sonra topallayarak da olsa 4 adım atamıyorsanız, alçı, atel ya da sargı içinde ağrı, uyuşma veya morarma artıyorsa ya da topuğun arkasında ani bir “çat” sesi veya tekme yemiş gibi bir hisle ağrı başladıysa (özellikle o ayağın üzerinde tek başına parmak ucuna kalkamıyorsanız) acil servise gidin. Baldırda şişlik, ağrı ve kızarıklık pıhtı belirtisi olabilir: aynı gün, gerekirse acil serviste değerlendirilmelisiniz; buna nefes darlığı ya da göğüs ağrısı eklenirse 112'yi arayın. Ayakta ya da ayak bileğinde giderek artan kızarıklık, sıcaklık ve şişlik varsa, özellikle ateş eşlik ediyorsa, aynı gün, gerekirse acil serviste değerlendirilmelisiniz. Diyabetiniz varsa ayakta soğukluk, renk değişikliği ya da siyahlaşan, kötü kokan bir yara için acil servise gidin; yeni bir yara ya da kızarık, sıcak veya şiş bir bölge için ateş olmasa bile aynı gün bir hekime başvurun. Dinlenmekle geçmeyen, geceleri uyandıran ağrı ya da nedensiz kilo kaybı varsa beklemeden bir hekime başvurun.",
     [
         ("Topuk",
          "Sabah ilk adımlarda topuğa saplanan ağrı çoğunlukla ayak tabanındaki bağ dokusunun (plantar fasya) zorlanmasından kaynaklanır; hastaların büyük çoğunluğu ameliyatsız düzelir, ama iyileşme aylar sürebilir. Büyüme çağındaki bir çocukta koşup zıpladıktan sonra artan topuk ağrısı Sever hastalığını düşündürür; büyüme tamamlanınca geçer.",
          [("topuk-dikeni.html", "Topuk dikeni (plantar fasiit)"), ("sever-hastaligi.html", "Çocuklarda topuk ağrısı (Sever)")]),
         ("Aşil kirişi",
          "Topuğun hemen üstünde, kirişte ağrı, sabah tutukluğu ve kalınlaşma aşil tendinopatisini düşündürür; tedavinin temeli kademeli olarak artırılan yüklenme egzersizleridir. Ani bir “çat” sesi ya da bacağın arkasına biri vurmuş gibi bir his ise kirişin koptuğunu gösterebilir ve beklemeden acil servise başvurmayı gerektirir.",
          [("asil-tendinopatisi.html", "Aşil tendinopatisi"), ("asil-tendonu-kopmasi.html", "Aşil tendonu kopması")]),
         ("Bacak: kaval kemiği ve baldır",
          "Koşuya yeni başlayınca ya da antrenmanı hızla artırınca kaval kemiği boyunca başlayan sızı çoğu zaman birkaç haftada düzelir; asıl önemli olan kademeli olarak geri dönmektir. Kemikteki ağrı geniş bir alana yayılmayıp küçük bir noktada toplanıyorsa stres kırığı olabilir; hekime başvurun. Ani bir hamlede baldıra bıçak saplanmış gibi giren keskin ağrı baldır kası zorlanmasını düşündürür. Baldırda şişlik, kızarıklık ve ağrı ise pıhtı açısından aynı gün değerlendirilmelidir; özellikle belirgin bir zorlanma olmadan başladıysa ya da alçı, bot veya uzun bir hareketsizlik dönemindeyseniz.",
          [("kaval-kemigi-agrisi.html", "Kaval kemiği ağrısı"), ("baldir-kasi-zorlanmasi.html", "Baldır kası zorlanması")]),
         ("Ayak bileği: burkulma ve kırık",
          "Ayak bileği çoğunlukla içe doğru burkulur ve çoğu burkulma ameliyatsız iyileşir; erken ve kademeli yük verme ile egzersiz iyileşmeyi destekler, denge egzersizleri yeniden burkulma riskini azaltır. Yaralandıktan sonra topallayarak da olsa 4 adım atamıyorsanız ya da kemik üzerinde belirgin hassasiyet varsa kırık olabilir ve röntgen gerekir. Burkulmadan sonra ayağın dış kenarındaki uzun kemikte ağrı ve şişlik 5. tarak kemiği kırığını düşündürür.",
          [("ayak-bilegi-burkulmasi.html", "Ayak bileği burkulması"), ("ayak-bilegi-kirigi.html", "Ayak bileği kırığı sonrası"), ("besinci-metatars-kirigi.html", "Ayak dış kenarı (5. tarak kemiği) kırığı")]),
         ("Ön ayak ve parmaklar",
          "Ayak başparmağının diğer parmaklara doğru yatması ve ekleminin iç yanda kemiksi bir çıkıntı yapması halluks valgustur; çıkıntı egzersizle düzelmez, ama doğru ayakkabı, ped ve tabanlıkla ağrı çoğu zaman azalır. Parmak arasında, en sık 3. ve 4. parmaklar arasında yanma, batma ya da ayakkabının içinde çakıl taşı varmış gibi bir his Morton nöromasını düşündürür. Adımı iterken başparmağın kökünde ağrı ve tutukluk, eklemin kireçlenmesine bağlı olabilir. Başparmak ekleminde birden başlayan kızarık, sıcak ve çok ağrılı şişlik ise gut olabilir; hekime başvurun.",
          [("halluks-valgus.html", "Halluks valgus"), ("ayak-basparmagi-kireclenmesi.html", "Ayak başparmağı kireçlenmesi"), ("morton-noromasi.html", "Morton nöroması"), ("gut-hastaligi.html", "Gut hastalığı", "Genel")]),
         ("Ayak yapısı ve sinirler",
          "Düztabanlık çoğu kişide soruna yol açmaz; ağrı varsa, kavis sonradan düştüyse ya da yalnızca tek ayak etkilendiyse değerlendirme gerekir. Diyabeti olan birinde ayaklarda yanma, karıncalanma ve uyuşma diyabetik nöropatiyi düşündürür; her gün yapılan ayak kontrolü yaraları erken yakalamaya yardım eder. Yanma ve uyuşma yalnızca tek ayağın tabanındaysa tarsal tünel sendromu da akla gelir. Ayak ucunuzu kaldıramıyor, yürürken yere takılıyorsa (düşük ayak) beklemeden hekime başvurun.",
          [("duztabanlik.html", "Düztabanlık"), ("diyabetik-noropati.html", "Diyabetik nöropati"), ("tarsal-tunel-sendromu.html", "Tarsal tünel sendromu"), ("dusuk-ayak.html", "Düşük ayak")]),
     ]),
]

_AGAC_ICON = {
    "bel": '<svg viewBox="0 0 48 48" aria-hidden="true"><g fill="#d8b25e"><rect x="17" y="5" width="14" height="6" rx="3"/><rect x="16" y="14" width="16" height="6.5" rx="3.2"/><rect x="15" y="23.5" width="18" height="7" rx="3.5"/><rect x="14" y="33.5" width="20" height="7.5" rx="3.7"/></g><path d="M24 11v3M24 20.5v3M24 30.5v3" stroke="#8fa476" stroke-width="2.4" stroke-linecap="round"/><path d="M11 37c-3 0-5 2-5 5M37 37c3 0 5 2 5 5" stroke="#e2ab47" stroke-width="2" stroke-linecap="round" fill="none"/></svg>',
    "boyun": '<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="12" r="8" fill="#8fa476"/><g fill="#d8b25e"><rect x="19.5" y="22" width="9" height="4.4" rx="2.2"/><rect x="19" y="28.4" width="10" height="4.4" rx="2.2"/></g><path d="M8 44c2-6 7-9 16-9s14 3 16 9" stroke="#8fa476" stroke-width="3" stroke-linecap="round" fill="none"/><path d="M33 9l4-2M34 14h4.5M15 9l-4-2M14 14H9.5" stroke="#e2ab47" stroke-width="2" stroke-linecap="round"/></svg>',
    "omuz": '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M6 14c3-4 7-5 10-4" stroke="#8fa476" stroke-width="3" stroke-linecap="round" fill="none"/><path d="M16 12L25 27L37 31" stroke="#8fa476" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M37 31l4-3M37 31l5 0M37 31l4 3" stroke="#8fa476" stroke-width="2.4" stroke-linecap="round"/><g fill="#d8b25e"><circle cx="16" cy="12" r="5"/><circle cx="25" cy="27" r="3.6"/><circle cx="37" cy="31" r="2.8"/></g></svg>',
    "diz": '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M12 8c4-3 12-3 16 0" stroke="#8fa476" stroke-width="3" stroke-linecap="round" fill="none"/><path d="M20 10L27 26L22 43H31" stroke="#8fa476" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/><g fill="#d8b25e"><circle cx="20" cy="10" r="5"/><circle cx="27" cy="26" r="4.6"/></g><path d="M35 22h4M35 27l4 1.5M34 31.5l3.5 2.5" stroke="#e2ab47" stroke-width="2.2" stroke-linecap="round"/></svg>',
    "ayak": '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M16 5V26C16 31 13 35 13 38C13 41 15 43 19 43H40C43 43 44 40 42 38C38 34 30 33 25 29V5" fill="none" stroke="#8fa476" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/><g fill="#d8b25e"><circle cx="20.5" cy="28" r="3.6"/><circle cx="16" cy="39" r="3.2"/><circle cx="37" cy="39.5" r="2.6"/></g></svg>',
}


def _agac_region_hrefs(r):
    out = []
    for c, rr in AGR:
        if r in rr.split():
            out.append(_re.search(r'href="([^"]+)"', c).group(1))
    return out


def agac_html():
    tabs, panels = [], []
    for k, (r, name, red_href, red, branches) in enumerate(AGAC_TREES):
        hrefs = _agac_region_hrefs(r)
        listed = {leaf[0] for _, _, leaves in branches for leaf in leaves if len(leaf) == 2}
        missing = [h for h in hrefs if h not in listed]
        extra = [h for h in listed if h not in hrefs]
        if extra:
            raise SystemExit(f"agac_part: {r} ağacında bölge listesinde olmayan rehber: {extra}")
        brs = list(branches)
        if missing:
            print(f"UYARI agac_part: {r} ağacına eklenmemiş rehber(ler): {missing} -> 'Diğer rehberler' dalına kondu")
            titles = {}
            for c, _ in AGR:
                h, t = _kc_info(c)
                titles[h] = t
            brs.append(("Diğer rehberler", "Bu bölgedeki diğer rehberler.", [(h, titles[h]) for h in missing]))
        n = len(hrefs)
        sel = "true" if k == 0 else "false"
        tabs.append(f'<button type="button" role="tab" id="agt-{r}" aria-controls="agp-{r}" aria-selected="{sel}" tabindex="{0 if k == 0 else -1}" data-t="{r}"><span>{name}</span><small><b>{n}</b> rehber</small></button>')
        items = []
        for i, (bt, bp, leaves) in enumerate(brs):
            lv = []
            for leaf in leaves:
                h, t = leaf[0], leaf[1]
                if len(leaf) > 2:
                    lv.append(f'<li class="x"><a href="{h}"><span>{t}</span><small>{leaf[2]}</small></a></li>')
                else:
                    lv.append(f'<li><a href="{h}"><span>{t}</span></a></li>')
            items.append(f'<li class="br" style="--i:{i};--r:{i + 1}"><div class="br-c"><h4><span class="br-n">{i + 1}</span><span>{bt}</span></h4><p>{bp}</p><ul class="lv">{"".join(lv)}</ul></div></li>')
        panels.append(f'''<div class="agac-tree" id="agp-{r}" role="tabpanel" aria-labelledby="agt-{r}" data-t="{r}"{"" if k == 0 else " hidden"}>
            <div class="agac-root">{_AGAC_ICON[r]}<div><b class="agac-rn">{name}</b><span class="agac-rc"><span><b>{n}</b> hastalık rehberi</span><span><b>{len(brs)}</b> dal</span></span></div></div>
            <ol class="agac-br">{"".join(items)}</ol>
            <p class="agac-red">{red} <a href="{red_href}">Ayrıntılı uyarı işaretleri →</a></p>
          </div>''')
    return f'''<div class="agac" id="agac">
          <div class="agac-hd">
            <div><p class="agac-k">Ağrı ağacı</p><h3>Ağrınız hangi dala uyuyor?</h3></div>
            <button type="button" class="agac-x" aria-expanded="true" aria-controls="agac-in"><span class="agac-o">Ağacı gizle</span><span class="agac-c">Ağacı göster</span></button>
          </div>
          <div id="agac-in">
            <p class="agac-p">Ağrının pek çok nedeni var. Bir bölge seçin: ağrı dallara ayrılır, her dal hangi durumda akla gelmesi gerektiğiyle anlatılır ve ilgili rehberlere götürür. Bu şema tanı koymaz, bir yol haritasıdır; bir ağrı birden fazla dala uyabilir.</p>
            <div class="agac-tabs" role="tablist" aria-label="Bölge">{"".join(tabs)}</div>
            {"".join(panels)}
          </div>
        </div>'''


AGAC_CSS = """
  .agac{margin:4px 0 30px;padding:22px clamp(14px,3vw,30px) 24px;border:1px solid var(--line);border-radius:18px;
    background:radial-gradient(120% 80% at 50% 0%,rgba(216,178,94,.08),transparent 60%),var(--ground-2)}
  .agac[hidden],.agac [hidden]{display:none!important}
  .agac-hd{display:flex;align-items:flex-start;justify-content:space-between;gap:14px}
  .agac-k{margin:0 0 2px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--sage);font-weight:600}
  .agac-hd h3{margin:0;font-family:var(--display);font-weight:400;font-size:clamp(22px,3vw,28px);line-height:1.2;color:var(--ink)}
  .agac-x{all:unset;cursor:pointer;flex:none;font-size:13px;color:var(--ink-soft);padding:7px 12px;border:1px solid var(--line-strong);border-radius:999px}
  .agac-x:hover{color:var(--ink);border-color:var(--foil)}
  .agac-x:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
  .agac-x[aria-expanded="true"] .agac-c,.agac-x[aria-expanded="false"] .agac-o{display:none}
  .agac-p{margin:10px 0 16px;max-width:70ch;font-size:15.5px;color:var(--ink-soft)}
  .agac-tabs{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 22px}
  .agac-tabs button{all:unset;cursor:pointer;display:flex;flex-direction:column;gap:1px;padding:9px 16px;border-radius:14px;border:1px solid var(--line-strong);color:var(--ink-soft);font-size:15px;line-height:1.3}
  .agac-tabs button small{font-size:12.5px;opacity:.8}
  .agac-tabs button small b{font-weight:600}
  .agac-tabs button:hover{border-color:var(--foil);color:var(--ink)}
  .agac-tabs button[aria-selected="true"]{background:var(--foil);border-color:var(--foil);color:var(--ground);font-weight:600}
  .agac-tabs button:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
  .agac-root{position:relative;z-index:1;display:flex;align-items:center;gap:12px;width:max-content;max-width:100%;margin:0 0 18px;padding:10px 18px 10px 12px;
    border:1px solid var(--foil);border-radius:999px;background:var(--panel);box-shadow:0 0 0 6px var(--ground-2)}
  .agac-root svg{width:42px;height:42px;flex:none}
  .agac-rn{display:block;font-family:var(--display);font-weight:400;font-size:20px;line-height:1.2;color:var(--ink)}
  .agac-rc{display:flex;flex-wrap:wrap;gap:0 12px;font-size:13.5px;color:var(--ink-soft)}
  .agac-rc b{color:var(--foil);font-weight:600}
  .agac-rc > span + span::before{content:"·";margin-right:12px;color:var(--muted)}
  .agac-br{--sp:11px;position:relative;list-style:none;margin:0;padding:0 0 0 34px;display:grid;gap:14px}
  .agac-br::before{content:"";position:absolute;left:calc(var(--sp) - 7px);top:-18px;bottom:8px;width:14px;transform-origin:top;
    background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='14' height='17'%3E%3Crect x='1' y='1.5' width='12' height='11' rx='4.5' fill='%23d8b25e' fill-opacity='.5'/%3E%3C/svg%3E") repeat-y center top}
  .br{position:relative}
  .br-c{position:relative;padding:14px 16px 15px;border:1px solid var(--line);border-radius:14px;background:rgba(28,40,25,.72)}
  .br-c::before{content:"";position:absolute;top:26px;left:-23px;width:23px;border-top:2px solid rgba(216,178,94,.55)}
  .br-c::after{content:"";position:absolute;top:21px;left:-28px;width:8px;height:8px;border-radius:50%;background:var(--gold);box-shadow:0 0 0 4px var(--ground-2)}
  .br h4{display:flex;align-items:center;gap:10px;margin:0 0 6px;font-size:17px;line-height:1.3;color:var(--ink);font-weight:600}
  .br-n{flex:none;display:grid;place-items:center;width:26px;height:26px;border-radius:50%;border:1px solid var(--foil);color:var(--foil);font-family:var(--display);font-size:15px;font-weight:400}
  .br p{margin:0 0 11px;font-size:14.5px;line-height:1.55;color:var(--ink-soft)}
  .lv{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:7px}
  .lv a{display:inline-flex;align-items:baseline;flex-wrap:wrap;gap:2px 7px;padding:6px 12px;border-radius:999px;border:1px solid var(--line-strong);color:var(--ink);font-size:14px;line-height:1.35;text-decoration:none}
  .lv a:hover{border-color:var(--foil);background:rgba(216,178,94,.1)}
  .lv a:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
  .lv .x a{border-style:dashed;border-color:rgba(143,164,118,.7)}
  .lv .x small{font-size:11.5px;color:var(--sage);letter-spacing:.02em}
  .agac-red{margin:20px 0 0;padding:12px 14px;border-left:3px solid var(--gold);border-radius:0 10px 10px 0;background:rgba(226,171,71,.08);font-size:14.5px;line-height:1.55;color:var(--ink-soft);max-width:none}
  .agac-red b{color:var(--ink)}
  .agac-red a{white-space:nowrap}
  @media (min-width:860px){
    .agac-root{margin:0 auto 20px}
    .agac-br{padding:0;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:68px;row-gap:0}
    .agac-br::before{left:calc(50% - 7px)}
    .br{grid-column:1;grid-row:var(--r) / span 2;padding-bottom:16px}
    .br:nth-child(even){grid-column:2}
    .br:nth-child(odd) .br-c::before{left:auto;right:-35px;width:35px}
    .br:nth-child(odd) .br-c::after{left:auto;right:-38px}
    .br:nth-child(even) .br-c::before{left:-35px;width:35px}
    .br:nth-child(even) .br-c::after{left:-38px}
    .br:nth-child(even){margin-top:48px}
  }
  .agac.pre .agac-br::before{transform:scaleY(0)}
  .agac.pre .br{opacity:0;transform:translateY(14px)}
  .agac.go .agac-br::before{transform:none;transition:transform .9s cubic-bezier(.2,.7,.2,1)}
  .agac.go .br{opacity:1;transform:none;transition:opacity .5s ease,transform .5s ease;transition-delay:calc(var(--i) * 90ms + 150ms)}
"""

AGAC_JS = """<script>
(function(){
  var box = document.getElementById('agac'); if (!box) return;
  var sec = document.getElementById('agrilar'), bar = sec && sec.querySelector('.filt');
  var tabs = [].slice.call(box.querySelectorAll('[role="tab"]')), inner = document.getElementById('agac-in'), tog = box.querySelector('.agac-x');
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  function grow(){
    if (reduce) return;
    box.classList.remove('go'); box.classList.add('pre');
    void box.offsetWidth;
    requestAnimationFrame(function(){ box.classList.remove('pre'); box.classList.add('go'); });
  }
  function pick(t, anim){
    tabs.forEach(function(b){
      var on = b.getAttribute('data-t') === t;
      b.setAttribute('aria-selected', on ? 'true' : 'false'); b.tabIndex = on ? 0 : -1;
      document.getElementById(b.getAttribute('aria-controls')).hidden = !on;
    });
    if (anim) grow();
  }
  function curFilter(){ var b = bar && bar.querySelector('[aria-pressed="true"]'); return b ? b.getAttribute('data-f') : 'tum'; }
  tabs.forEach(function(b, i){
    b.addEventListener('click', function(){
      var t = b.getAttribute('data-t');
      if (b.getAttribute('aria-selected') === 'true') return;
      pick(t, true);
      var f = curFilter();
      if (bar && f !== 'tum' && f !== t) { var fb = bar.querySelector('[data-f="' + t + '"]'); if (fb) fb.click(); }
    });
    b.addEventListener('keydown', function(e){
      var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (!d) return;
      e.preventDefault(); var n = tabs[(i + d + tabs.length) % tabs.length]; n.focus(); n.click();
    });
  });
  if (tog) tog.addEventListener('click', function(){
    var open = tog.getAttribute('aria-expanded') !== 'true';
    tog.setAttribute('aria-expanded', open ? 'true' : 'false'); inner.hidden = !open;
    if (open) grow();
  });
  if (bar) bar.addEventListener('click', function(e){
    var b = e.target.closest('button'); if (!b) return;
    var f = b.getAttribute('data-f'), has = tabs.some(function(x){ return x.getAttribute('data-t') === f; });
    if (f === 'tum') { box.hidden = false; return; }
    if (!has) { box.hidden = true; return; }
    var was = box.hidden; box.hidden = false;
    var sel = box.querySelector('[role="tab"][aria-selected="true"]');
    if (!sel || sel.getAttribute('data-t') !== f) pick(f, true); else if (was) grow();
  });
  if (!reduce && 'IntersectionObserver' in window) {
    box.classList.add('pre');
    var io = new IntersectionObserver(function(es){ if (es[0].isIntersecting) { io.disconnect(); box.classList.remove('pre'); box.classList.add('go'); } }, {threshold: .08});
    io.observe(box);
  }
})();
</script>
"""
