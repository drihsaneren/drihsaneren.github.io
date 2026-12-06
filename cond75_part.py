# -*- coding: utf-8 -*-
# KAS DÜĞÜMLERİ VE MİYOFASİYAL AĞRI (Hastalık rehberi; bölge: genel; 6 Aralık 2026).
# Kullanıcı isteği (6 Aralık 2026): "hastalık rehberine bir şeyler ekleyelim". En sık görülen sıkıntılarla bağlantılı:
# boyun, bel, stres ve diş sıkma sayfalarına bağlanır; bilimdeki tartışma (tanının güvenilirliği) açıkça anlatılır.

_ex2("my_side", "side", "Ense ve omzu yana germe", "Sağ elinizle oturduğunuz sandalyenin kenarını tutun. Sol kulağınızı sol omzunuza doğru yaklaştırın; boynunuzun ve omzunuzun sağ yanında hafif bir gerginlik hissedeceksiniz. Omzunuzu kaldırmayın, nefesinizi tutmayın.", "20–30 saniye tutun, her iki yana 3 kez")
_ex2("my_chin", "chin", "Çene içe çekme", "Dik oturun, gözleriniz karşıya baksın. Başınızı eğmeden çenenizi düz bir çizgide geriye çekin, çift çene yapar gibi. Ensenizin uzadığını hissedin, 5 saniye tutup bırakın.", "10 tekrar, günde 2–3 kez")
_ex2("my_shrug", "ly_shrug", "Omuz kaldırıp bırakma ve çevirme", "Dik oturun. Omuzlarınızı kulaklarınıza doğru kaldırın, bir an tutun ve nefes verirken bırakın. Ardından omuzlarınızı önce öne, sonra arkaya doğru yavaşça çevirin. Uzun süre masa başında kaldığınızda mola olarak da yapabilirsiniz.", "5–10 tekrar")
_ex2("my_thor", "thor", "Göğüs kafesini açma", "Sırtı alçak bir sandalyeye oturun, ellerinizi ensenizde birleştirin. Dirseklerinizi yana açın; ellerinizle başınızı öne çekmeyin ya da itmeyin. Sandalyenin üst kenarını dayanak alarak göğsünüzü tavana doğru açın ve hafifçe geriye esneyin. Boynunuzu değil sırtınızı esnetin.", "5–10 tekrar")
_ex2("my_row", "row", "Lastik bantla kürek çekme", "Lastik bandı göğüs hizasında, kapıyı kapatarak kapı arasına sıkıştırın ya da sağlam bir yere bağlayın; çekerken kapının açılmayacağından emin olun. Bandın uçlarını tutup dirseklerinizi gövdenize yakın tutarak geriye çekin, kürek kemiklerinizi birbirine yaklaştırın. Omuzlarınızı kaldırmayın; yavaşça başlangıca dönün.", "10–15 tekrar, 2–3 set, haftada 2–3 gün")
_ex2("my_walk", "walk", "Tempolu yürüyüş", "Kollarınızı serbestçe sallayarak, konuşabileceğiniz ama şarkı söylemekte zorlanacağınız bir hızda yürüyün. Uzun süre oturduğunuz günlerde kısa yürüyüş molaları da verebilirsiniz.", "Günde 10–30 dakika")

MY_FAQ = [
    ("Kas düğümü gerçekten bir düğüm mü?", "Hayır. Kas, bir ip gibi düğümlenmez; “düğüm” parmakla hissedilen sert ve hassas noktayı anlatan bir halk deyimidir. Tıpta bu noktalara tetik nokta denir. Bu noktaların kasta tam olarak neye karşılık geldiği hâlâ araştırılıyor ve tartışılıyor."),
    ("Masajla düğüm çözülür mü?", "Tetik noktaya elle bası gibi yöntemlerden sonra boyun ve sırt üst kısmındaki ağrı ilk birkaç haftada azaldı; ancak bu çalışmalarda tedavisiz karşılaştırma grubu yoktu ve uzun vadeli etkisi araştırılmadı. Etki varsa bunun bir düğümü “çözerek” mi, yoksa sinir sisteminin ağrıyı işleyişini etkileyerek mi olduğu bilinmiyor. Araştırmalar çoğunlukla kısa vadeli sonuçlara bakıyor; germe, güçlendirme ve ağrıyı besleyen stres, uyku ve duruş gibi etkenlerin ele alınması da önerilir."),
    ("Röntgen, MR ya da kan tahlili gerekir mi?", "Tanı için genellikle gerekmez; tanı muayeneyle konur. Tetik noktayı rutin olarak gösteren bir kan tahlili ya da standart bir görüntüleme yöntemi yoktur; ultrason gibi yöntemler daha çok araştırmalarda kullanılıyor. Ağrı başka bir hastalığı düşündürüyorsa ya da düzelmiyorsa hekiminiz başka nedenleri dışlamak için tetkik isteyebilir; D vitamini eksikliği ya da tiroidin az çalışması gibi ağrıya katkıda bulunabilecek durumlara da bakılabilir."),
    ("Fibromiyaljiden farkı ne?", "Miyofasiyal ağrı bölgeseldir: belirli kaslarda, gergin bir bant içinde hassas noktalar bulunur ve bastırınca ağrı başka bir yere yansıyabilir. Fibromiyaljide ağrı bedenin birçok bölgesine yayılmıştır ve 3 aydan uzun sürer; yorgunluk, dinlendirmeyen uyku, düşünme ve bellek güçlüğü sık eşlik eder. İki durum aynı kişide birlikte görülebilir."),
    ("Ne zaman geçer?", "Yeni başlayan miyofasiyal ağrı çoğu zaman kendiliğinden ya da basit önlemlerle geçer. Ağrı 3 aydan uzun sürerse süreğen (kronik) sayılır; uzun süren miyofasiyal ağrının seyri daha zor olabilir. Bu durumda uyku, stres, duruş ve eşlik eden hastalıklar gibi ağrıyı besleyen etkenleri ele almak önem kazanır."),
]

MY_SRC = [
    "Dua A, Chang KV. " + ext("https://www.ncbi.nlm.nih.gov/books/NBK499882/", "Myofascial pain syndrome") + ". StatPearls. Güncelleme: 13 Nisan 2025.",
    "StatPearls. " + ext("https://www.ncbi.nlm.nih.gov/books/NBK535344/", "Myofascial pain") + ". Güncelleme: 21 Ekim 2025.",
    "Steen JP, Jaiswal KS, Kumbhare D. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC11998975/", "Myofascial pain syndrome: an update on clinical characteristics, etiopathogenesis, diagnosis, and treatment") + ". Muscle Nerve. 2025;71(5):889–910.",
    "Fernández-de-las-Peñas C, Dommerholt J. " + ext("https://academic.oup.com/painmedicine/article-abstract/19/1/142/4091339", "International consensus on diagnostic criteria and clinical considerations of myofascial trigger points: a Delphi study") + ". Pain Med. 2018;19(1):142–150.",
    "Lucas N, Macaskill P, Irwig L, Moran R, Bogduk N. " + ext("https://researchers.westernsydney.edu.au/en/publications/reliability-of-physical-examination-for-diagnosis-of-myofascial-t/", "Reliability of physical examination for diagnosis of myofascial trigger points: a systematic review of the literature") + ". Clin J Pain. 2009;25(1):80–89.",
    "Quintner JL, Bove GM, Cohen ML. " + ext("https://core.ac.uk/download/146517071.pdf", "A critical evaluation of the trigger point phenomenon") + ". Rheumatology (Oxford). 2015;54(3):392–399 (bağlantı: yazar sürümü).",
    "Mata Diz JB, de Souza JRLM, Leopoldino AAO, Oliveira VC. " + ext("https://pubmed.ncbi.nlm.nih.gov/27989732/", "Exercise, especially combined stretching and strengthening exercise, reduces myofascial pain: a systematic review") + ". J Physiother. 2017;63(1):17–22.",
    "Lew J, Kim J, Nair P. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC8183542", "Comparison of dry needling and trigger point manual therapy in patients with neck and upper back myofascial pain syndrome: a systematic review and meta-analysis") + ". J Man Manip Ther. 2021;29(3):136–146.",
    "Behm DG, Wilke J. " + ext("https://link.springer.com/10.1007/s40279-019-01149-y", "Do self-myofascial release devices release myofascia? Rolling mechanisms: a narrative review") + ". Sports Med. 2019;49(8):1173–1181.",
    "Santos IS, Dibai-Filho AV, dos Santos PG, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC10893730", "Effects of foam roller on pain intensity in individuals with chronic and acute musculoskeletal pain: a systematic review of randomized trials") + ". BMC Musculoskelet Disord. 2024.",
    "Wijsman J, Grundlehner B, Penders J, Hermens H. " + ext("https://research.utwente.nl/en/publications/trapezius-muscle-emg-as-predictor-of-mental-stress-2/", "Trapezius muscle EMG as predictor of mental stress") + ". Wireless Health 2010. ACM; 2010:155–163.",
    "Treede RD, Rief W, Barke A, et al. " + ext("https://pmc.ncbi.nlm.nih.gov/articles/PMC4450869", "A classification of chronic pain for ICD-11") + ". Pain. 2015;156(6):1003–1007.",
    "Wolfe F, Clauw DJ, Fitzcharles MA, et al. " + ext("https://www.fai2r.org/wp-content/uploads/2018/11/Anx_tuto_fibromyalgie_FAI2R-wolfe2016.pdf", "2016 revisions to the 2010/2011 fibromyalgia diagnostic criteria") + ". Semin Arthritis Rheum. 2016;46(3):319–329.",
    SRC_BLANPIED,
]

MY_CSS = """
  .my-map{display:grid;grid-template-columns:minmax(0,1fr) 230px;gap:clamp(18px,4vw,40px);align-items:center}
  @media (max-width:820px){.my-map{grid-template-columns:1fr}}
  .my-map svg{width:100%;max-width:230px;height:auto;display:block;margin:0 auto}
  .my-map .bd{fill:none;stroke:#8fa476;stroke-width:5;stroke-linecap:round;stroke-linejoin:round}
  .my-map .sc{fill:none;stroke:rgba(236,229,207,.35);stroke-width:2.5}
  .my-map .tp{fill:#d8b25e}
  .my-map .rg{fill:none;stroke:#e2ab47;stroke-width:2;stroke-dasharray:3 4;opacity:.7}
  @media (prefers-reduced-motion:no-preference){.my-map .rg{animation:mypl 2.6s ease-in-out infinite}}
  @keyframes mypl{50%{opacity:.15}}
  .my-tag{display:inline-block;font-size:11.5px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;color:var(--muted);margin-top:4px}
  .my-vs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-top:8px}
  @media (max-width:700px){.my-vs{grid-template-columns:1fr}}
"""

# Sırttan görünüş: tetik noktaların sık görüldüğü kaslardan ikisi (trapez kasının üst bölümü, kürek kemiği üzerindeki infraspinatus)
MY_MAP = '''<svg viewBox="0 0 230 270" role="img" aria-labelledby="my-map-t"><title id="my-map-t">Sırttan görünüşte, kas düğümlerinin sık görüldüğü bölgeler: boyun ile omuz arasındaki trapez kasının üst bölümü ve kürek kemiklerinin üzerindeki kaslar.</title>
  <circle cx="115" cy="34" r="20" fill="#8fa476"/>
  <path class="bd" d="M104 54 V68 M126 54 V68"/>
  <path class="bd" d="M104 68 C84 70 58 74 44 86 M126 68 C146 70 172 74 186 86"/>
  <path class="bd" d="M44 86 L36 160 M186 86 L194 160"/>
  <path class="bd" d="M58 92 C60 140 66 190 74 246 M172 92 C170 140 164 190 156 246"/>
  <path class="sc" d="M72 100 L104 98 L96 150 Z M158 100 L126 98 L134 150 Z"/>
  <path class="sc" d="M115 70 V246" stroke-dasharray="4 7"/>
  <circle class="rg" cx="80" cy="76" r="15"/><circle class="tp" cx="80" cy="76" r="6"/>
  <circle class="rg" cx="150" cy="76" r="15"/><circle class="tp" cx="150" cy="76" r="6"/>
  <circle class="rg" cx="90" cy="120" r="13"/><circle class="tp" cx="90" cy="120" r="5"/>
  <circle class="rg" cx="140" cy="120" r="13"/><circle class="tp" cx="140" cy="120" r="5"/>
</svg>'''

MY_BODY = f'''<header class="page">
  <div class="wrap">
    <a class="back" href="bilgi.html">{BACK}Bilgi köşesi</a>
    <p class="eyebrow">Hastalık rehberi</p>
    <h1>Kas düğümleri ve miyofasiyal ağrı</h1>
    <p class="lede">Ensede, omuzda ya da sırtta parmakla bastırınca ağrıyan, bazen ağrıyı başka bir yere yansıtan sert noktalar mı var? Halk arasında bunlara “kas düğümü”, tıpta “tetik nokta” denir; bu noktalarla birlikte görülen bölgesel kas ağrısına da miyofasiyal ağrı sendromu adı verilir. Ağrınız gerçektir; yeni başlayan ağrı çoğunlukla kendiliğinden ya da basit önlemlerle geçer. Bu rehber kas düğümlerinin ne olduğunu, bilimin bu konuda neyi bilip neyi tartıştığını, neyin işe yaradığını ve evde yapabileceğiniz altı egzersizi anlatıyor.</p>
    <p class="meta">Son güncelleme: 6 Aralık 2026</p>
  </div>
</header>

<main>
  <section>
    <div class="wrap">
      <div class="stats">
        <div class="stat"><b>%30–93</b><span>Kas-iskelet ağrısıyla başvuranlarda bildirilen görülme oranı; kaynaklara göre çok değişiyor</span></div>
        <div class="stat"><b>3 bulgu</b><span>Uzman uzlaşısında tanının temeli: gergin bant, aşırı hassas nokta, yansıyan ağrı</span></div>
        <div class="stat"><b>3 ay</b><span>Bundan uzun süren ya da tekrarlayan ağrı süreğen (kronik) ağrı sayılır</span></div>
        <div class="stat"><b>~1 puan</b><span>Egzersizle kısa vadede ağrıdaki ortalama azalma (0–10); germe ve güçlendirme birlikte yapıldığında yaklaşık 2 puan (az sayıda, küçük çalışma)</span></div>
      </div>
    </div>
  </section>

  <section id="nedir">
    <div class="wrap">
      <div class="my-map">
        <div>
          <h2>Kas düğümü nedir?</h2>
          <p class="soft">Kasın içinde, gergin bir bant boyunca parmakla bulunabilen, bastırınca ağrıyan küçük, sert noktalara tetik nokta denir. Bastırıldığında ağrı yalnızca o noktada değil, başka bir bölgede de hissedilebilir; buna yansıyan ağrı denir. Yansıyan his her zaman ağrı değildir: derin bir sızı, karıncalanma ya da yanma gibi de hissedilebilir.</p>
          <p class="soft">Kendiliğinden ya da hareketle ağrı yapan noktalara <b>aktif</b>, yalnızca bastırınca ağrıyan noktalara <b>gizli (latent)</b> tetik nokta denir. En sık boyun, omuz ve sırtta; özellikle ense ile omuz arasındaki trapez kasında, kürek kemiğinin üzerindeki kaslarda, omuz kuşağında görülür; diş sıkanlarda çene kaslarında da görülebilir.</p>
          <ul class="dots">
            <li>Bölgesel, derin, sızlayan kas ağrısı</li>
            <li>Bastırınca ağrıyan sert nokta ve ağrının başka bir yere yansıması</li>
            <li>Kasta tutukluk ve hareket kısıtlılığı</li>
            <li>Uyku bozukluğu ve ruh hâlinde çökkünlük eşlik edebilir</li>
          </ul>
        </div>
        {MY_MAP}
      </div>
    </div>
  </section>

  <section id="neden">
    <div class="wrap two">
      <div>
        <h2>Neden olur?</h2>
        <p class="soft">Nedeni tam olarak bilinmiyor. Kasın fazla ya da az kullanılmasıyla aşırı yüklenmesinin rol oynadığı düşünülüyor. Ağrıyı başlatabilen ya da sürdürebilen etkenler:</p>
        <ul class="dots">
          <li>Kas yaralanması ya da tekrarlayan zorlanma</li>
          <li>Uzun süre aynı duruşta kalmak; başın öne uzandığı duruş boyun ve omuz kaslarına binen yükü artırabilir</li>
          <li>Süreğen stres: kasların uzun süre kasılı kalmasına yol açabilir</li>
          <li>Uykusuzluk</li>
          <li>Diş sıkma ve hareketsiz yaşam</li>
          <li>D vitamini ya da demir eksikliği, tiroidin az çalışması</li>
        </ul>
      </div>
      <div>
        <h2>Stres ve kaslar</h2>
        <p class="soft">Zihinsel stres sırasında ense ve omuzdaki trapez kasının elektriksel etkinliği artabilir; süreğen stres de kasların uzun süre kasılı kalmasına yol açabilir. Bu yüzden miyofasiyal ağrıda stresi ve uykuyu ele almak da tedavinin bir parçasıdır. Stresin boyna ve bele nasıl yansıdığını <a href="stres-boyun-bel.html">stres, boyun ve bel ağrısı</a> rehberinde, gün içinde uygulayabileceğiniz kısa bir seansı <a href="gorunmez-canta.html">Görünmez Çanta</a>'da bulabilirsiniz.</p>
        <p class="soft">Çene kaslarındaki ağrı ve sabah çene yorgunluğu için <a href="dis-sikma.html">diş sıkma</a> rehberine de bakabilirsiniz.</p>
      </div>
    </div>
  </section>

  <section id="bilim">
    <div class="wrap">
      <p class="eyebrow">Bilim ne biliyor, ne tartışıyor?</p>
      <h2>Tanı muayeneyle konur, ama tartışma sürüyor</h2>
      <div class="kinds">
        <div class="kind"><h3>Test yok</h3><dl><dt>Tanı</dt><dd>Tanı öykü ve muayeneyle konur. Tetik noktayı gösteren bir kan tahlili ya da yaygın kullanılan bir görüntüleme yöntemi yoktur; tetkikler daha çok başka nedenleri dışlamak için istenir.</dd></dl></div>
        <div class="kind"><h3>Ölçütlerde birlik yok</h3><dl><dt>2018 uzlaşısı</dt><dd>12 ülkeden 60 uzmanın katıldığı bir uzlaşı çalışmasında gergin bant, aşırı hassas nokta ve yansıyan ağrı temel bulgular olarak önerildi. Yine de tek tip bir tanı ölçütü yok.</dd></dl></div>
        <div class="kind"><h3>Muayeneler uyuşmayabilir</h3><dl><dt>2009 derlemesi</dt><dd>Dokuz çalışmanın hiçbiri tüm kalite ölçütlerini karşılamadı. Hassasiyet gibi kişinin bildirdiği bulgularda muayene edenler arasındaki uyum daha yüksek, gergin bant ve yerel seğirme yanıtı gibi elle hissedilen bulgularda daha düşüktü. Yazarlara göre fizik muayene şimdilik tetik nokta tanısında güvenilir bir test olarak önerilemez.</dd></dl></div>
        <div class="kind"><h3>Kuram tartışmalı</h3><dl><dt>2015 eleştirisi</dt><dd>Bazı araştırmacılar tetik nokta kuramının kanıtlanmış gibi sunulduğunu, kas hassasiyetinin sinir bilimine dayanan bir açıklama gerektirdiğini ve tedavi sonuçlarında beklenti gibi etkenlerin göz ardı edilemeyeceğini savunuyor.</dd></dl></div>
      </div>
      <div class="callout"><p>Bu tartışma ağrınızın var olup olmadığıyla ilgili değil, nasıl açıklanacağıyla ilgili. Pratikte anlamı şu: “Düğümü çözmek” ya da “fasyayı serbest bırakmak” bir açıklama modelidir, kanıtlanmış bir mekanizma değildir. Örneğin köpük silindiri gibi araçların fasyayı serbest bıraktığı fikrini destekleyen yeterli kanıt yok. Tedavi seçerken mekanizma vaatlerine değil, işe yaradığı gösterilen yaklaşımlara bakmak daha doğrudur.</p></div>
    </div>
  </section>

  <section id="fark">
    <div class="wrap">
      <h2>Fibromiyaljiyle karıştırmamak</h2>
      <div class="my-vs">
        <div class="kind"><h3>Miyofasiyal ağrı</h3><ul class="dots"><li>Bölgesel ağrı</li><li>Belirli kaslarda, gergin bant içinde hassas noktalar</li><li>Bastırınca ağrı başka bir yere yansıyabilir</li><li>Tedavi belirli kaslara ve ağrıyı besleyen etkenlere odaklanır</li></ul></div>
        <div class="kind"><h3>Fibromiyalji</h3><ul class="dots"><li>Bedenin birçok bölgesine yayılmış, 3 aydan uzun süren ağrı</li><li>Yaygın hassasiyet; gergin bant ve yansıyan ağrı beklenmez</li><li>Yorgunluk, dinlendirmeyen uyku, düşünme ve bellek güçlüğü sık eşlik eder</li><li>Tedavi bütün bedeni ele alır: düzenli egzersiz, uyku, stres yönetimi</li></ul></div>
      </div>
      <p class="soft" style="margin-top:14px">İki durum aynı kişide birlikte görülebilir. Ayrıntılar için <a href="fibromiyalji.html">fibromiyalji</a> rehberine bakabilirsiniz.</p>
    </div>
  </section>

  <section id="tedavi">
    <div class="wrap">
      <p class="eyebrow">Tedavi</p>
      <h2>Neler işe yarıyor?</h2>
      <p class="soft">Miyofasiyal ağrının tedavisini inceleyen çalışmaların çoğu küçük ve kısa süreli; bu yüzden aşağıdaki sonuçlar yeni çalışmalarla değişebilir.</p>
      <div class="kinds">
        <div class="kind"><h3>Egzersiz</h3><dl><dt>Germe ve güçlendirme</dt><dd>8 çalışmayı ve 255 kişiyi kapsayan bir derlemede egzersiz, hiçbir şey yapmamaya ya da çok az müdahaleye göre kısa vadede ağrıyı 0–10'luk ölçekte yaklaşık 1 puan azalttı. Germe ve güçlendirme birlikte yapıldığında azalma yaklaşık 2 puandı. Yeti kaybında belirgin fark görülmedi; egzersiz, iki çalışmada karşılaştırıldığı elektrik tedavisi ya da kuru iğnelemeden farklı bulunmadı.</dd></dl><span class="my-tag">Küçük-orta etki; ilk adım</span></div>
        <div class="kind"><h3>Elle tedavi</h3><dl><dt>Tetik noktaya bası, masaj</dt><dd>Boyun ve sırt üst kısmındaki miyofasiyal ağrıda 6 çalışma ve 241 kişiyi kapsayan bir derlemede tetik noktaya yönelik elle tedavi ile kuru iğneleme 1–4 haftalık izlemde birbirinden farklı bulunmadı; iki grupta da ağrı ve işlev düzeldi. Çalışmalarda tedavisiz karşılaştırma grubu olmadığı için düzelmenin ne kadarının tedaviden kaynaklandığı bilinmiyor.</dd></dl><span class="my-tag">Kısa vadede rahatlatabilir; kanıt sınırlı</span></div>
        <div class="kind"><h3>Kuru iğneleme</h3><dl><dt>Araştırmalar</dt><dd>Sahte uygulamaya göre kısa vadede ağrıda azalma bildirildi; elle tedaviden üstün bulunmadı. ABD fizyoterapi kılavuzu (2017) uzun süren, hareket kısıtlılığıyla seyreden boyun ağrısında birleşik tedavinin parçası olarak seçenekler arasında sayıyor.</dd><dt>Not</dt><dd>Türkiye'de yalnızca yetkili hekimler uygulayabilir.</dd></dl><span class="my-tag">Seçeneklerden biri</span></div>
        <div class="kind"><h3>Köpük silindiri ve masaj topu</h3><dl><dt>2024 derlemesi</dt><dd>Kas-iskelet ağrısında köpük silindirini inceleyen çalışmalar az ve birbirinden farklı; altı çalışmadan yalnızca ikisinde egzersize eklendiğinde ağrıda ek yarar görüldü. Derleme, ağrı için kullanımını destekleyecek netlikte bir sonuç bulamadı.</dd></dl><span class="my-tag">Kanıt sınırlı; rahatlatıyorsa kullanılabilir</span></div>
        <div class="kind"><h3>Isı ve elektrik uygulamaları</h3><dl><dt>Isı</dt><dd>Ilık uygulama bazı kişileri rahatlatır; etkisi araştırmalarda net değil.</dd><dt>TENS</dt><dd>Kısa süreli rahatlama sağlayabilir; sahte uygulamadan üstün olduğu ve kalıcı etkisi gösterilmemiştir.</dd></dl><span class="my-tag">Destekleyici</span></div>
        <div class="kind"><h3>Stres, uyku ve duruş</h3><dl><dt>Öneri</dt><dd>Gevşeme ya da farkındalık gibi stresle baş etme yöntemleri, düzenli uyku, iyi beslenme, çalışma ortamını düzenlemek ve tekrarlayan zorlanmalardan kaçınmak önerilir. Ağrıya katkıda bulunan D vitamini eksikliği gibi durumlar varsa ele alınmalıdır.</dd></dl><span class="my-tag">Ağrıyı besleyen etkenler</span></div>
        <div class="kind"><h3>İlaçlar</h3><dl><dt>Araştırmalar</dt><dd>Sık kullanılan ağrı kesicilerin bu sendromdaki etkisini sınayan çalışmalar yetersiz. İlaç kullanıp kullanmayacağınıza hekiminiz karar verir.</dd></dl><span class="my-tag">Hekim kararı</span></div>
      </div>
    </div>
  </section>

  <section id="evde">
    <div class="wrap">
      <h2>Evde kendinize bakım</h2>
      <ul class="tx">
        <li><b>Mola</b><span>Uzun süre aynı duruşta kalıyorsanız sık sık kalkın, omuzlarınızı gevşetin; <a href="mola-zamanlayicisi.html">mola zamanlayıcısı</a> hatırlatabilir.</span></li>
        <li><b>Germe ve güçlendirme</b><span>Aşağıdaki egzersizleri düzenli yapın; bir derlemede ikisinin birlikte yapılması daha yararlı göründü.</span></li>
        <li><b>Hafif bası</b><span>Hassas noktaya parmaklarınızla ya da duvara yasladığınız bir topla nazikçe bastırmayı deneyebilirsiniz; kanıtı sınırlı, rahatlatıyorsa kullanın. Keskin ağrıya kadar zorlamayın; morarma ya da artan ağrı olursa bırakın.</span></li>
        <li><b>Ilık uygulama</b><span>Rahatlatıyorsa ılık bir havlu ya da duş kullanabilirsiniz; cildinizi koruyun ve uyurken uygulamayın.</span></li>
        <li><b>Stres ve uyku</b><span><a href="kas-gevsetme.html">Kas gevşetme</a> ve <a href="uyku.html">iyi uyku</a> rehberleri yardımcı olabilir.</span></li>
      </ul>
    </div>
  </section>

  <section id="egzersizler">
    <div class="wrap">
      <p class="eyebrow">Evde egzersiz</p>
      <h2>Boyun, omuz ve sırt için altı egzersiz</h2>
      <p class="soft">İlk dördü germe ve hareket açıklığı, beşincisi güçlendirme, altıncısı genel hareket için. Hareketleri ağrısız aralıkta, yavaşça yapın ve nefesinizi tutmayın. Ağrı belirgin artıyorsa hareketi küçültün; uyuşma, karıncalanma ya da güçsüzlük olursa durun ve bir hekime ya da fizyoterapiste danışın.</p>
      {ex_grid(["my_side", "my_chin", "my_shrug", "my_thor", "my_row", "my_walk"])}
    </div>
  </section>

  <section id="sss">
    <div class="wrap">
      <h2>Sık sorulan sorular</h2>
      {faq(MY_FAQ)}
    </div>
  </section>

  <section id="uyari">
    <div class="wrap">
      <h2>Ne zaman hemen başvurmalı?</h2>
      <p class="soft">Kas ağrısı çoğunlukla zararsızdır. Aşağıdaki durumlar ise başka bir soruna ya da acil bir duruma işaret edebilir.</p>
      <p class="soft"><strong>Hemen 112'yi arayın ya da acil servise gidin:</strong></p>
      <ul class="dots redflags">
        <li>Boyun, omuz, kol ya da çene ağrısına göğüs ağrısı, nefes darlığı ya da terleme eşlik ediyorsa</li>
        <li>Yüzde kayma, konuşma bozukluğu ya da bir kolda veya bacakta ani başlayan güçsüzlük ya da uyuşma</li>
        <li>Ani başlayan, alışılmadık şiddette boyun ya da ense ağrısıyla birlikte baş dönmesi, çift görme, yutma güçlüğü ya da dengesizlik</li>
        <li>Ciddi bir kaza ya da yüksekten düşmeden sonra boyun ağrısı, özellikle kollarda veya bacaklarda uyuşma ya da güçsüzlükle birlikteyse (boynunuzu hareket ettirmeyin)</li>
        <li>Ani başlayan, hayatınızın en şiddetli baş ağrısı</li>
        <li>Ateşle birlikte ense sertliği</li>
        <li>İdrar yapamama ya da tutamama, dışkı kaçırma; kasık, makat ya da uyluk iç yüzünde uyuşma</li>
        <li>Ağır bir egzersizden sonra yaygın kas ağrısı ya da güçsüzlükle birlikte koyu renkli (çay renginde) idrar</li>
      </ul>
      <p class="soft"><strong>Beklemeden bir hekime başvurun:</strong></p>
      <ul class="dots redflags">
        <li>Kollarda ya da bacaklarda giderek artan güç kaybı, ellerde beceriksizlik, yürürken dengesizlik</li>
        <li>Hafif bir düşme ya da darbeden sonra başlayan ve geçmeyen ağrı</li>
        <li>50 yaş üstünde yeni başlayan baş ağrısı ya da çiğnerken çenede ağrı (aynı gün; görme bozukluğu eşlik ediyorsa acil servise gidin)</li>
        <li>50 yaş üstünde iki omuzda ve kalçada, sabahları belirgin tutuklukla birlikte yeni başlayan ağrı</li>
        <li>Ateş, titreme, nedensiz kilo kaybı ya da kanser öyküsüyle birlikte ağrı</li>
        <li>Dinlenmekle geçmeyen, giderek artan şiddetli gece ağrısı</li>
      </ul>
      <p class="soft">Ağrı bedenin birçok yerine yayıldıysa ve yorgunluk ya da dinlendirmeyen uyku eşlik ediyorsa bir hekimle görüşmeyi planlayın; fibromiyalji gibi durumlar değerlendirilebilir.</p>
      {CTA_CARD("Kas ağrınız", "kas düğümleri ve miyofasiyal ağrı")}
    </div>
  </section>

  <section>
    <div class="wrap col sources">
      <p class="eyebrow">Kaynaklar</p>
      {src_list(MY_SRC)}
    </div>
  </section>
</main>'''

page("miyofasiyal-agri.html", "Kas Düğümleri ve Miyofasiyal Ağrı",
     "Kas düğümü (tetik nokta) nedir, miyofasiyal ağrı neden olur, bilim neyi biliyor ve neyi tartışıyor, fibromiyaljiden farkı, neler işe yarıyor, evde altı egzersiz ve uyarı işaretleri.",
     "miyofasiyal-agri.html", NECK_CSS + MY_CSS, MY_BODY, "",
     seo_title="Kas Düğümleri ve Miyofasiyal Ağrı: Nedir, Ne İşe Yarar? | İhsan Eren",
     condition="Miyofasiyal ağrı sendromu", faq_items=MY_FAQ)
