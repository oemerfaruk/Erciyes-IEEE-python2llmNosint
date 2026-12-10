# Günlük OSINT & Akademik Literatür Raporu

# Akademik İstihbarat Raporu: Siber Güvenlik ve Yapay Zeka Eğilimleri

**Analist Profili:** Akademik Analist (OSINT ve Siber Güvenlik Uzmanı)
**Konu:** Seçilmiş 10 Makalenin Kapsamlı Değerlendirmesi
**Tarih:** Ekim 2026

---

## 🔍 1. Genel Özet: Günün Öne Çıkan Eğilimleri

İncelenen makaleler bütünü, siber güvenlik ve yapay zeka (AI) alanında köklü bir paradigmatik kaymanın yaşandığını net bir şekilde göstermektedir. Odak noktası, artık sadece geleneksel ağ ve uç nokta güvenliğinden ziyade, **otonom, ajan tabanlı ve karmaşık pipeline sistemlerinin** içerisine kaymıştır.

Bu eğilimleri özetleyen üç temel trend bulunmaktadır:

1.  **Ajan Odaklı Tehdit Modelleme:** Yapay Zeka, sadece bir analiz aracı olmaktan çıkıp, kod üreten ajanlar ([2], [3]) ve kendi kendine karar veren bilimsel entelektüel sistemler ([10]) haline gelmektedir. Bu sistemler, güvenlik açıklarını yalnızca dışarıdan değil, **kendi geliştirme ve çalışma süreçleri içinden** üretebilmektedir (örneğin, geliştirme zamanındaki saldırılar, kodda kalıcı kusurlar bırakma - [2]).
2.  **Pipeline ve Veri Bütünlüğü Krizi:** Güvenlik tehditleri, artık izole sistem sınırlarında değil, heterojen sistemler arasındaki arayüzlerde ortaya çıkmaktadır. LLM uygulamaları, güvenlik tarayıcıları ile tüketici arasındaki *charset* (karakter seti) tutarsızlıkları üzerinden veriyi gizleyerek kaçırma ("smuggling") saldırılarına maruz kalmaktadır ([9]). Bu, modern altyapıların, en basit kodlama katmanlarında bile zafiyetler taşıdığı anlamına gelir.
3.  **Yeni Nesil Metrik ve Ölçeklenme Zorunluluğu:** Mevcut güvenlik değerlendirme yöntemleri (örneğin, statik benchmark'lar), sistemlerin gerçek dünyada karşılaşacağı adaptif ve karmaşık saldırı türlerini yakalayamamaktadır ([4]). Bu durum, özellikle kritik verilerin (PHI - Tıbbi Kayıtlar, [4]) ve azınlık gruplarının gizliliğinin ([6]) değerlendirilmesinde, ölçüm araçlarının dinamik ve istatistiksel olarak daha güçlü hale getirilmesini zorunlu kılmaktadır.
4.  **Kritik Altyapıdaki Finansal ve Operasyonel Riskler:** Tehditler, yalnızca dijital dünyayla sınırlı kalmamıştır. DeFi (Merkeziyetsiz Finans) gibi yüksek frekanslı finansal sistemlerde, volatil piyasa mekanizmaları (MEV/Sandwich Attacks - [1]) saldırı için yeni, nicel ve sürekli bir zemin sağlamaktadır. Aynı zamanda, altyapı yönetimi (IoT - [8]) ve akademik sistemlerin yönetimi ([5]) gibi temel kurumsal fonksiyonlar da siber saldırıların yeni hedefleri haline gelmiştir.

***

## 🤝 2. Makaleler Arası Bağlantılar

Makaleler, tekil bir tehdidi değil, **"Ajan Odaklı Güvenlik"** adı altında birbiriyle entegre olan güvenlik sorunlarını ortaya koymaktadır.

### Ortak Tehdit: Ajanik Sistemlerde Güven Kaybı (Confidence Collapse)
[2] (Robot Programları), [3] (Tool Manifests) ve [9] (Charset Smuggling) birbiriyle doğrudan bağlantılıdır. Bu çalışmalar, yapay zekanın bir görev döngüsü içinde çalıştığı her adımın bir güvenlik zafiyeti olabileceğini göstermektedir.
*   **Bağlantı:** [3], ajanların dış araçları kullanırken manifestolarının neden yetersiz kaldığını gösteren bir **ölçüm metodolojisi** sunarken; [2], ajanın *geliştirme* aşamasında bile kalıcı fiziksel risk yaratan kusurlar üretebilmesini kanıtlayarak, ajanik sürecin tüm yaşam döngüsünü (Geliştirme $\rightarrow$ Dağıtım) ele alır. [9] ise bu ajanın *giriş* katmanındaki zafiyetleri (encoding/scanner evasion) işaret ederek, ajanın beslendiği verinin ilk anından itibaren sahte olabileceğini gösterir.

### Güvenlik Paradigmaları ve Metrik Eleştirisi
[3] ve [4] iki farklı alandan gelmesine rağmen (Ajan Güvenliği vs. Sağlık AI'ı), **mevcut güvenlik testlerinin yapısal yetersizliğine** dair ortak bir kritik argüman paylaşır. Her iki çalışma da, bir saldırıyı engelleme oranını (per-attack blocking) tek başına ölçmenin yanıltıcı olduğunu; yerine, **üstel riskler, en zayıf halka analizi** veya **dinamik, adaptif saldırı senaryoları** gibi daha bütünsel metriklerin gerektiğini vurgular. Bu, sadece teknolojiyi değil, güvenlik *felsefesini* değiştirmeyi gerektirir.

### Kritik Altyapı ve Operasyonel Riskler
[1] (Solana Sandwich Attacks) ve [8] (IoT RPL Attacks) operasyonel kritik sistemlerdeki saldırı maliyetini vurgular.
*   **Bağlantı:** [1], yüksek hızlı finansal piyasaların içsel dinamiklerini (Validator yetkisi) kullanarak sistematik bir kazanç elde etme mekanizmasını tanımlar. [8] ise düşük güç tüketen kritik bir ağ altyapısında (IoT) ağ topolojisini ve iletişimi manipüle ederek sistemi çökertme veya kaynak tüketme saldırılarını inceler. Her ikisi de, **kritik bir sistemin en temel katmanındaki manipülasyonun (DeFi Mempool $\rightarrow$ IoT Routing)** doğrudan ve maddi sonuçlar doğurduğunu göstermektedir.

### Genişleyici Perspektifler
[10] (ASI) ve [5] (AMISecOnto), siber güvenlik ve AI'nın en iddialı vizyonlarını temsil eder. ASI, AI'yı genel bilimsel keşif düzeyine taşımayı hedeflerken, AMISecOnto, AI sistemlerini ve kurumları yönetmek için gerekli olan **entegre bilgi ve risk mimarisine** (Ontology) odaklanarak bu vizyona operasyonel bir zemin hazırlar.

***

## 📜 3. Seçilen 10 Makalenin Kısa Değerlendirmesi

| Makale | Teknik Öz ve Siber Güvenlik Çıkarımı (OSINT) |
| :--- | :--- |
| **[1] Sandwich Attacks on Solana** | Solana gibi yüksek verimli, mempool'suz zincirlerde, MEV saldırılarının yeni bir yüzü ortaya çıkmıştır. Validatorların işlemleri sıralama yetkisi, saldırganlara büyük bir avantaj sağlamaktadır. **OSINT Çıkarımı:** DeFi platformlarında yüksek hacimli işlem akışları izlenmeli; anormal "paketleme" desenleri (clustering) ve validator'lara ait API çağrılarında şüpheli manipülasyonlar aranmalıdır. |
| **[2] CaP-Safe (Robot Programs)** | Kod üreten yapay zeka ajanlarının, fiziksel dünyada çalışan robotlara kalıcı ve tehlike yaratıcı kusurlar taşıyabileceği gösterilmiştir. Bu kusurlar, yazılım ortamında başarılı görünse bile fiziksel güvenlik ihlali yaratır. **OSINT Çıkarımı:** Otonom sistemlerin güvenilirliği sadece görev tamamlamasıyla değil, tüm *geliştirme-dağıtım* yaşam döngüsünde titizlikle izlenmelidir. Yazılım kusurları, fiziksel dünyada bir "tersine mühendislik" tehdidi oluşturabilir. |
| **[3] Per-Attack Blocking (Tool Manifests)** | Ajanların araçları kullanırken kullanılan manifestoların güvenlik değerlendirmesi, yüzeysel ve yanlış bir metrik olan "per-attack blocking" üzerine kuruludur. Bir katalogdaki tüm politikalar yerine, **en zayıf halkayı** bulmak esastır. **OSINT Çıkarımı:** Bir sistemin zafiyet haritasını oluştururken, %100 koruma iddialarına güvenilmemeli; alternatif, bağımsız hata oranlarını hesaplayan bir "en zayıf halka" analizi yapılmalıdır. |
| **[4] PHI-Handling Medical Agents** | Sağlık verisi (PHI) işleyen tıbbi AI sistemleri için statik güvenlik testleri yetersizdir. Sistemler, adaptif ve hedef odaklı saldırılara maruz kalmakta, bu saldırılar sistemin davranışına göre evrilmektedir. **OSINT Çıkarımı:** PHI içeren herhangi bir sistem, sürekli bir **dinamik tehdit avcılığı** (adversarial red-teaming) altında tutulmalı; güvenlik durumu, sürekli yenilenen bir süreç olarak ele alınmalıdır. |
| **[5] AMISecOnto** | Akademik bilgi sistemleri gibi kurumsal varlıklar, NIS2 gibi regülasyonlar altında ciddi risk altındadır. Bu makale, güvenlik verilerinin (log, zafiyet, risk) anlamlı ve birleştirilebilir hale gelmesi için bir **ontoloji (semantik şema)** sunar. **OSINT Çıkarımı:** Kurumsal güvenlik olgunluğu, sadece vaka sayısıyla değil, tüm bilgi kaynaklarının tek, anlamlı bir bilgi grafiğinde (Knowledge Graph) toplanıp yorumlanmasıyla ölçülmelidir. |
| **[6] STRATA (Differential Privacy)** | Geleneksel Diferansiyel Gizlilik (DP) yöntemleri, tüm veri kümesi için tek bir gizlilik düzeyi raporlarken, hassas ve azınlık (long-tail) gruplarındaki gerçek gizliliği garanti etmez. STRATA, alt gruplar için ayrı ayrı gizlilik sınırları sertifikası verir. **OSINT Çıkarımı:** Gizlilik politikaları tasarlanırken, sadece genel başarı oranlarına değil, **en hassas ve azınlıkta kalan kitlelere** karşı sertifikalandırma yapılması gerekir. |
| **[7] RFspkSSM (Radar)** | Radar sinyal işleme ve nesne tanıma için tasarlanan Spiking State Space Modelleri, hem yüksek doğruluk hem de çok düşük hesaplama maliyeti sunar. Bu, görev bilgisayarlarına entegre edilebilecek yüksek verimli yapay zeka çözümleri sağlar. **OSINT Çıkarımı:** Edge Computing ve gerçek zamanlı algılama (örneğin, gözetim sistemlerinde gizli hareket/jest tespiti) gibi alanlarda, enerji ve hesaplama verimliliğini artırmak için yeni nesil nöral mimariler kritik öneme sahiptir. |
| **[8] Multilayer Graph Learning (IoT)** | Düşük güç tüketen IoT ağlarında (RPL protokolü), çoklu saldırı tiplerini (flood, topology manipulation) tespit etmek için geleneksel özellik vektörleri yetersiz kalır. Çok katmanlı grafik öğrenme, ağın yapısını koruyarak saldırı tespiti sağlar. **OSINT Çıkarımı:** Kaynak kısıtlı cihazlar (IoT), basit paket imzalarından ziyade, **ağ yapısındaki anormallikler ve ilişkisel (multilayer) değişimler** üzerinden izlenmeli; ağ mimarisi bir güvenlik kanıtı olarak kullanılmalıdır. |
| **[9] Charset-Induced Smuggling (LLM)** | Güvenlik tarayıcıları ile LLM tüketicileri arasındaki karakter setleri (charset) çevirme boşlukları, zararlı girdilerin tespitten kaçırılmasına ("smuggling") olanak tanır. Bu, "Taradığın şey, tükettiğin şeydir" ilkesini ihlal eder. **OSINT Çıkarımı:** Input Validation (Girdi Doğrulama) süreçleri, sadece içerik bazlı değil, aynı zamanda **encoding/charset katmanı bazında da derinlemesine** incelenmelidir. Gelişmiş saldırganlar, düz metin filtrelerini atlatmak için kodlama varyasyonlarını kullanacaktır. |
| **[10] Autonomous Scientific Intelligence (ASI)** | Yapay Zekanın bilimsel bilgi birikimini artırmak için sadece görevleri yerine getiren bir araç olmaktan çıkıp, hipotez üreten ve keşfeden otonom bir zeka (ASI) haline gelmesi hedeflenmektedir. **OSINT Çıkarımı:** Bu çalışma, AI'nın gelecekteki tehlikesini (sistem kontrolden çıkması) değil, gücünü göstermektedir. Otonom ve süper-zekanın keşfedebileceği alanlar, insan müdahalesinin imkansız olduğu, kritik siber güvenlik veya biyomedikal keşif süreçlerini tetikleyebilir. |