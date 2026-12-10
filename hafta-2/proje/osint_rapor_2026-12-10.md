# Günlük OSINT & Akademik Literatür Rapor

# OSINT & Siber Güvenlik Akademik Analiz Raporu
**(10 Makale Temelinde)**

**Analist Notu:** Sunulan 10 makale, günümüzün en kritik ve hızla gelişen iki disiplini olan Yapay Zeka (AI) ve dağıtık sistemler/kritik altyapı (Blockchain, IoT, Sağlık) arasındaki kesişim noktasını derinlemesine incelemektedir. Temel eğilim, güvenlik odaklı çözümlerin artık yalnızca kod düzeyindeki zafiyetleri değil, sistemlerin *mimari*, *veri akışı* ve *süreçsel* bütünlüğünü (pipelines) ele alması gerektiği yönündedir.

---

## 1. Genel Özet (Günün Öne Çıkan Eğilimleri)

Bu araştırma grubundan çıkan temel eğilimler, modern tehditlerin doğasının **"Tek Noktadan Sistemsel Zafiyetlere Geçiş"** olduğu yönündedir. Güvenlik sorunları artık tek bir uygulamanın içine sıkışmış "bug"lar olmaktan çıkmış, **bütünsel mimari risklere (Architectural Risks)**, **veri işleme süreçlerine (Pipeline Risks)** ve **yanlış ölçüm metriklerine (Measurement Gaps)** dönüşmüştür.

**Öne Çıkan 3 Ana Eğilim:**

1. **Akıllı Ajanların Kırılganlıkları (The Fragility of Intelligent Agents):** LLM'ler, robot programlama ajanları ve araç kullanan yapay zeka sistemleri (Tool-Using Agents) büyük bir güç kazansa da, zafiyetleri programın tamamlanma başarısı yerine *gelişim süreci* ve *fiziksel dağıtım ortamına* sızmaktadır. Bu, güvenlik odaklı değerlendirmelerin (CaP-Safe, Tool Manifests) yaşam döngüsü boyunca sürdürülmesi zorunluluğunu ortaya koyar.
2. **Altyapı ve Protokol Temelli İstismar (Infrastructure & Protocol Exploitation):** Saldırganlar, kodun kendisinden çok, altyapının temel kurallarını ve mimarisini hedef almaktadır. Bu, Solana'daki *Validator Yetkisi* üzerinden Sandwich Attack'ler, IoT ağlarındaki *RPL Protokolü* manipülasyonları veya Kurumsal BT sistemlerindeki (AMIS) *veri modelleme* eksiklikleri üzerinden gerçekleşmektedir.
3. **Ölçüm Paradigmasının Çöküşü (Collapse of Measurement Paradigms):** Geleneksel güvenlik testleri, sistemlerin gerçeği yansıtmadığı tespit edilmiştir. Statik benchmark'lar (PHI ajanları), "Per-Attack Blocking" (Araç Manifestleri) veya genel DP seviyeleri (STRATA) gibi mevcut metrikler, adaptif ve çoklu tehdit senaryolarını yakalayamamaktadır. Yeni nesil güvenlik, *dinamik* ve *kompozisyonel* riskleri ölçmeyi gerektirmektedir.

---

## 2. Makaleler Arası Bağlantılar (Synergy and Shared Threats)

Bu makaleler, tek bir tehdit türüne değil, modern teknolojilerin *Risk Zinciri* üzerindeki genel zafiyetlere odaklanarak birbirini tamamlamaktadır:

### A. Yapay Zeka Ajanları ve Pipeline Güvenliği Odağı (The AI Agent Pipeline Risk Cluster)
Makale [2] (CaP-Safe), [3] (Tool Manifests) ve [9] (PoisonedChar) bu kümenin temelini oluşturur. Hepsi, bir yapay zeka sisteminin çıktı üretme sürecini değil, çıktının *oluşturulduğu*, *işlendiği* ve *çevreye uygulandığı* aşamaları hedef almaktadır.
*   **Bağlantı:** Eğer [3] gösteriyorsa ki bir ajanın kullandığı araç katalogları zafiyetli yazarlardan dolayı güvenilmezse, bu zafiyet [9]'daki gibi charset boşlukları aracılığıyla *sisteme sızabilir* ve [2]'deki gibi bir ajanın ürettiği kodun *fiziksel güvenliğini* tehlikeye atabilir.
*   **Derinleşme:** [4] (PHI Medical Agents), bu riski kritik sağlık alanına taşıyarak, sadece teknik bir sızmayı değil, aynı zamanda *yasal uyumluluk* ve *klinik risk* boyutunu ekler.

### B. Mimari ve Protokolsel Güvenlik Odağı (The Architectural Integrity Cluster)
Makale [1] (Sandwich Attacks), [8] (IoT Network) ve [5] (AMISecOnto) bu alandadır.
*   **Bağlantı:** [1], bir blockchain'in temel çalışma yapısındaki (Validator yetkisi) tek tip, merkezileşmiş bir riskin nasıl istismar edildiğini gösterir. [8] bu prensibi, dağıtık ve kaynak kısıtlı IoT protokollerine (RPL) uyarlar; saldırı vektörü, protokolün *yapısal* bütünlüğüne (multilayer graph) odaklanır. [5] ise bu mimari riskleri, kurumsal bir BT sistemi içinde, *yasal bir gereklilik* (NIS2) çerçevesinde nasıl semantik bir bilgi grafiği ile yönetileceğini gösterir.

### C. Ölçüm Metriklerinin Sınırlılıkları Meta-Tezi (The Limits of Measurement Meta-Thesis)
[3], [4] ve [6] birbiriyle uyumlu bir eleştirel çerçeve sunar.
*   **Bağlantı:** [3], "Per-attack blocking" gibi basit metriklerin riskin *kompozisyonel* doğasını kaçırdığını söyler. [4] bunu genişleterek, statik skorların *adaptif* saldırıları kaçırdığını iddia eder. [6] ise bu mantığı gizlilik alanına taşır; genel bir DP seviyesi raporlamak yerine, her *küçük alt popülasyon* (long-tail) için ayrı bir koruma sertifikası gerekliliğini vurgular. Bu üç makale, **"Ne ölçüyorsanız, onu koruyabilirsiniz; ama bugünkü metrikler bize gerçeği göstermiyor"** tezini desteklemektedir.

---

## 3. Seçilen 10 Makalenin Kısa Değerlendirmesi

**[1] Into a Darker Forest: Unveiling and Quantifying Sandwich Attacks on Solana**
*   **Öz:** Solana ekosistemindeki Maximal Extractable Value (MEV) faaliyetlerinin en zararlı biçimi olan "sandwich saldırılarını" sistematik olarak inceleyen ilk çalışma. Validator'ların mutlak işlem sırası kontrolünü kullanarak bu saldırıların gerçekleştiğini nicel olarak kanıtlamıştır.
*   **OSINT Çıkarımı:** Bu, merkeziyetsiz finans (DeFi) alanındaki risk profilinin yalnızca akıllı sözleşme zafiyetleri değil, aynı zamanda *altyapı kontrolü* (validator/leader) ile doğrudan ilgili olduğunu göstermesi açısından hayati bir OSINT göstergesidir.

**[2] CaP-Safe: Benchmarking Adversarial Robustness of Agent-Generated Robot Programs**
*   **Öz:** Kod üreten ajanlar tarafından geliştirilen otonom robot programlarının, geliştirme ve dağıtım aşamalarında adversarial saldırılara karşı gösterdiği fiziksel güvenliği (safety) değerlendiren bir benchmark sunar. Görev başarı ortalama bir güvenlik garantisi değildir.
*   **OSINT Çıkarımı:** Ajan tabanlı fiziksel sistemlerde (örneğin otonom araçlar, endüstriyel robotlar) risk analizi yapılırken, sadece yazılım testi değil, tüm *otonom yaşam döngüsü* (life-cycle) izlenmelidir.

**[3] Per-Attack Blocking Hides Catalog Vulnerability: A Weakest-Link Analysis of Tool Manifests**
*   **Öz:** Araç kullanan yapay zeka ajanlarının güvenlik mekanizmalarındaki (manifestler) "per-attack blocking" metriğinin yanlış olduğunu kanıtlar. Gerçek zafiyet, en zayıf politikaya sahip kaynağın (weakest link) ürettiği birleşme riski (composition risk) ile ölçülmelidir.
*   **OSINT Çıkarımı:** LLM ekosistemlerinde (LlamaIndex, Agent Frameworks), güvenlik kontrollerinin etkinliğini ölçmek için basit başarı oranları yerine, *en az güvenli bileşenin* etkisi hesaplanmalıdır.

**[4] Static Benchmarks Are Not Enough: The Need for Dynamic, Adversarial Evaluation of PHI-Handling Medical Agents**
*   **Öz:** Tıbbi süreçlerde Hassas Sağlık Bilgisi (PHI) işleyen yapay zeka ajanları için geleneksel, statik güvenlik testlerinin yetersiz olduğunu savunur. Bu ajanlar, adaptif saldırganlara karşı *dinamik ve güncel* olarak test edilmelidir.
*   **OSINT Çıkarımı:** Yüksek riskli altyapılarda (sağlık, finans), uyumluluk (HIPAA, GDPR) yalnızca bir sertifika değil, sürekli ve adaptif bir denetim sürecini gerektirir.

**[5] AMISecOnto: An Ontology-Driven Framework for NIS2-Aligned Cybersecurity Analysis in Academic Management Information Systems**
*   **Öz:** Akademik bilgi sistemlerindeki (AMIS) kritik veri ve risk yönetimini, NIS2 Direktifi uyumlu bir şekilde sağlamak için bir bilgi grafiği (ontology) sunar. Bu, log, varlık ve zafiyet verilerini semantik olarak yapılandırmaktadır.
*   **OSINT Çıkarımı:** Büyük kurumsal yapılarda (üniversiteler, hastaneler) güvenlik yönetimi, ham veriyi toplamak yerine, veriler arasındaki *semantik ilişkileri* kurarak (ontology) olay farkındalığını (situational awareness) artırmayı gerektirir.

**[6] STRATA: Certified Per-Subpopulation Privacy Bounds for Long-Tail Vision under Differential Privacy**
*   **Öz:** Diferansiyel Gizliliği (DP) kullanan görsel modellerin, sadece genel veri setine değil, özellikle nadir sınıflara (long-tail) yayılan gizlilik korumasını sertifikalandıran bir denetim mekanizması (STRATA) sunar.
*   **OSINT Çıkarımı:** Gizlilik odaklı AI sistemlerinde, genel ortalama gizlilik seviyesine güvenmek yanıltıcıdır. En çok korunmaya ihtiyaç duyan nadir grupların (outlier/minority classes) koruma seviyeleri ayrı ayrı denetlenmelidir.

**[7] RFspkSSM: Spiking State Space Models for Efficient Radar Target Recognition**
*   **Öz:** Radar sinyal işlemesi için enerji verimli ve seyrek olay tabanlı hesaplama sunan yeni nesil "Spiking State Space Models" (RFspkSSM) önerir. Bu model, yüksek doğrulukla (96.8%) düşük parametre sayısını birleştirir.
*   **OSINT Çıkarımı:** Bu çalışma doğrudan bir siber güvenlik konusu olmasa da, kaynak kısıtlı (low-power) gömülü sistemlerde (IoT, askeri/savunma) AI güvenliği için yeni nesil, yüksek verimli hesaplama mimarilerinin önemi olduğunu göstermektedir.

**[8] Overhead-Aware Multilayer Graph Learning for Network-Managed Multi-Attack Detection in RPL-Based Low-Power IoT Networks**
*   **Öz:** Kaynak kısıtlı IoT ağ protokolü (RPL) üzerindeki birden fazla saldırı türünü (flooding, manipülasyon) tespit etmek için çok katmanlı grafik öğrenme (Multilayer GCN) framework'ü sunar. Ağ yapısını (topology) korumak kritik öneme sahiptir.
*   **OSINT Çıkarımı:** IoT güvenliğinde, sadece bireysel düğümlere (nodes) bakmak yetersizdir; ağın *yapısal ilişkilerini* (routing, link-quality) temsil eden grafiksel yaklaşımlar, karmaşık saldırı paternlerini tespit etmek için zorunludur.

**[9] What You Scan Is Not What You Consume: Charset-Induced Smuggling in LLM Application Pipelines**
*   **Öz:** Güvenlik tarayıcıları ile LLM uygulama akışları arasındaki *charset (karakter seti) işleme boşluklarını* kullanarak güvenlik atlatma (scanner evasion) mekanizması ("PoisonedChar") geliştirir. Sızma, veri akışının farklı aşamaları arasındaki eşitsiz uygulamadan kaynaklanmaktadır.
*   **OSINT Çıkarımı:** Uygulama güvenliği, bir bileşenin (scanners) güvenirliğine değil, farklı bileşenler arasındaki *veri formatı ve karakter kodlaması tutarlılığına* bağlıdır. Bu, AI ve veri işlem hattı güvenlik risklerinin en ince ve kritik noktasıdır.

**[10] Towards Autonomous Scientific Intelligence**
*   **Öz:** Yapay Zeka için bir araştırma paradigması olan Otonom Bilimsel Zeka (ASI) kavramını tanıtır. Amacı, AI'ı önceden tanımlanmış görevlerden çıkararak, hipotez ve soru alanlarını özerk olarak keşfeden, insan uzmanlığına yaklaşan bir yetenek seviyesine taşımaktır.
*   **OSINT Çıkarımı:** Bu, güncel güvenlik tehditlerinin aksine bir geleceğe odaklanan vizyoner bir çalışmadır. ASI, keşif yeteneği sayesinde, gelecekteki siber saldırı vektörlerinin *bizzat kendisini* yaratma potansiyeline sahip olabilir, bu da gelecekteki güvenlik savunma paradigmalarının tamamen değişeceği anlamına gelir.