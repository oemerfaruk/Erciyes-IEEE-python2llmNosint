<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:00629B,100:3776AB&height=200&section=header&text=Python%20×%20LLM%20×%20OSINT&fontSize=42&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=Erciyes%20Üniversitesi%20IEEE%20Student%20Branch%20•%20Computer%20Society&descAlignY=58&descSize=16" width="100%"/>

<a href="https://git.io/typing-svg"><img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&pause=1000&color=3776AB&center=true&vCenter=true&width=600&lines=print(%22Merhaba+D%C3%BCnya!%22);Python'u+%C3%B6%C4%9Fren+%F0%9F%90%8D;Yerel+LLM+%C3%A7al%C4%B1%C5%9Ft%C4%B1r+%F0%9F%A6%99;Kendi+OSINT+arac%C4%B1n%C4%B1+yaz+%F0%9F%95%B5%EF%B8%8F;2+hafta%2C+7+ders%2C+1+proje+%F0%9F%9A%80" alt="Typing SVG" /></a>

<br/>

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-000000?style=for-the-badge&logo=ollama&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![OSINT](https://img.shields.io/badge/OSINT-Ethical%20Only-red?style=for-the-badge&logo=hackthebox&logoColor=white)
![IEEE](https://img.shields.io/badge/IEEE-Computer%20Society-00629B?style=for-the-badge&logo=ieee&logoColor=white)

</div>

---

## 👋 Hoş Geldin!

Bu repo, **Erciyes Üniversitesi IEEE Student Branch – Computer Society (CS) Komitesi** tarafından düzenlenen **2 haftalık Python, LLM ve OSINT eğitiminin** resmi ders deposudur. Her dersin notları, kodları ve alıştırmaları buraya yüklenecek.

Hiç kod yazmamış olsan bile sorun değil. İlk hafta Python'un temellerini sıfırdan anlatıyoruz. İkinci hafta bu temellerin üstüne **yapay zekâyı** ve **açık kaynak istihbaratı (OSINT)** ekliyoruz. Eğitimin sonunda internetten veri toplayan, bu veriyi veritabanına kaydeden ve **yerel bir LLM ile rapor yazan** kendi OSINT aracını geliştirmiş olacaksın. 🎯

<div align="center">
  <img src="https://media.giphy.com/media/qgQUggAC3Pfv687qPC/giphy.gif" width="380" alt="coding gif"/>
  <br/>
  <sub><i>Sen, eğitimin sonunda 👆</i></sub>
</div>

---

## 🗺️ Yol Haritası

```mermaid
flowchart LR
    A[🐍 Python Temelleri] --> B[⚙️ Fonksiyonlar & Hatalar]
    B --> C[💾 Dosya, Veritabanı & Web]
    C --> D[🧠 LLM Giriş]
    D --> E[🦙 Python + Ollama]
    E --> F[🛡️ İstihbarat, Güvenlik & Etik]
    F --> G[🕵️ OSINT Aracı]

    style A fill:#3776AB,color:#fff
    style B fill:#3776AB,color:#fff
    style C fill:#3776AB,color:#fff
    style D fill:#7B2CBF,color:#fff
    style E fill:#7B2CBF,color:#fff
    style F fill:#C1121F,color:#fff
    style G fill:#C1121F,color:#fff
```

---

## 📅 1. Hafta: Python 🐍

> *"Önce yürümeyi öğren, sonra koşarsın."* Bu hafta OSINT aracımızın yapı taşlarını öğreniyoruz.

### 📘 Ders 1: Python'a Merhaba

| Konu | Neler öğreneceğiz? |
|---|---|
| 🧱 **Objeler ve Veri Yapıları** | Değişkenler, `int`, `float`, `str`, `bool`; `list`, `tuple`, `dict`, `set`. Python'da her şeyin bir obje olması ne demek? |
| 🔀 **Koşullu İfadeler** | `if` / `elif` / `else`, karşılaştırma ve mantık operatörleri, programın karar vermesi |
| 🔁 **Döngüler** | `for`, `while`, `range()`, `break` / `continue`, list comprehension |

### 📗 Ders 2: Kodunu Toparla, Hatalardan Korkma

| Konu | Neler öğreneceğiz? |
|---|---|
| 🧩 **Fonksiyonlar** | `def`, parametreler, varsayılan değerler, `return`, `*args` / `**kwargs`, kodu tekrar kullanılabilir yapmak |
| 🚨 **Hata Yakalama** | `try` / `except` / `else` / `finally`, yaygın hata türleri, kendi hatanı fırlatmak (`raise`) |

### 📙 Ders 3: Veriyle Tanış

| Konu | Neler öğreneceğiz? |
|---|---|
| 💾 **Dosya İşlemleri ve Veritabanı** | `open()` ve `with`, `.txt` / `.csv` / `.json` okuma-yazma, `sqlite3` ile tablo oluşturma ve sorgulama |
| 🌐 **İnternetten Veri Çekme** | HTTP nedir, `requests` ile istek atmak, JSON API'leri, `BeautifulSoup` ile basit web scraping |

<div align="center">
  <img src="https://media.giphy.com/media/LmNwrBhejkK9EFP504/giphy.gif" width="320" alt="python gif"/>
</div>

---

## 📅 2. Hafta: LLM ve OSINT 🧠🕵️

> *Artık Python biliyorsun. Şimdi ona bir beyin ve bir dedektif şapkası takıyoruz.* 🎩

### 🧠 Ders 4: LLM'lere Giriş
- Büyük Dil Modeli (LLM) nedir, nasıl çalışır?
- Token, bağlam penceresi (context window), sıcaklık (temperature)
- Prompt mühendisliğinin temelleri
- Bulut modeller ve yerel modeller: avantajlar ve dezavantajlar
- Halüsinasyon: LLM'ler neden bazen kendinden emin bir şekilde yanlış söyler? 🤥

### 🦙 Ders 5: Python ve Ollama
- Ollama kurulumu, model indirme ve çalıştırma
- Terminalden modelle sohbet
- Python'dan Ollama'ya istek atmak (`ollama` kütüphanesi / REST API)
- Sistem promptları, yapılandırılmış (JSON) çıktı almak
- Küçük bir proje: kendi komut satırı asistanın 🤖

### 🛡️ Ders 6: İstihbarat Türleri, Güvenlik ve Etik
- İstihbarat türleri: **OSINT**, HUMINT, SIGINT, GEOINT, IMINT...
- İstihbarat döngüsü: Planlama → Toplama → İşleme → Analiz → Raporlama
- Operasyonel güvenlik (OPSEC): araştırırken kendini nasıl korursun?
- **Hukuk ve etik:** KVKK, kullanım koşulları, `robots.txt`, rıza ve mahremiyet
- Neyi yapabiliriz, neyi **asla** yapmamalıyız? ⚖️

### 🕵️ Ders 7: OSINT Aracı Geliştirme (Final Projesi)

Öğrendiğimiz her şeyi tek bir projede birleştiriyoruz:

```mermaid
flowchart LR
    W[🌐 İnternet] -->|requests / scraping| T[🧹 Temizleme]
    T -->|pandas / regex| DB[(💾 SQLite)]
    DB --> L[🦙 Ollama LLM]
    L --> R[📄 Özet & Rapor]
```

1. **🌐 Veri Toplama:** Açık kaynaklardan (web sayfaları, API'ler, RSS) veri çekme
2. **🧹 Temizleme:** Gereksiz HTML'i ayıklama, tekrar eden kayıtları silme, formatı düzenleme
3. **💾 Kaydetme:** Temizlenen veriyi SQLite veritabanına yazma
4. **🧠 Analiz:** Toplanan bilgileri yerel LLM'e verip **özet** çıkarma
5. **📄 Raporlama:** Sonuçları okunabilir bir rapor (Markdown) olarak dışa aktarma

<div align="center">
  <img src="https://media.giphy.com/media/ZVik7pBtu9dNS/giphy.gif" width="320" alt="detective gif"/>
</div>

---

## 🛠️ Kurulum

Derslerden önce bilgisayarında şunların hazır olması işini kolaylaştırır:

### 1️⃣ Python
[python.org](https://www.python.org/downloads/) adresinden **Python 3.10 veya üstünü** indir.
> ⚠️ Windows'ta kurulumda **"Add Python to PATH"** kutucuğunu işaretlemeyi unutma!

```bash
python --version   # Python 3.10+ görmelisin
```

### 2️⃣ Kod Editörü
[VS Code](https://code.visualstudio.com/) + **Python** eklentisi öneriyoruz.

### 3️⃣ Repoyu Klonla

```bash
git clone <repo-linki>
cd Erciyes-IEEE
```

### 4️⃣ Sanal Ortam ve Kütüphaneler

```bash
# Sanal ortam oluştur
python -m venv venv

# Aktif et
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows

# Kütüphaneleri kur
pip install requests beautifulsoup4 pandas ollama
```

### 5️⃣ Ollama (2. hafta için)
[ollama.com](https://ollama.com/download) adresinden indir, sonra küçük bir model çek:

```bash
ollama pull gemma3:4b
ollama run gemma3:4b
```

> 💡 Bilgisayarın zayıfsa endişelenme. Derste düşük donanımda çalışan küçük modelleri de göstereceğiz.

---

## 📁 Repo Yapısı

```
Erciyes-IEEE/
├── 📂 hafta-1/
│   ├── 📂 ders-1-python-temelleri/
│   ├── 📂 ders-2-fonksiyonlar-ve-hatalar/
│   └── 📂 ders-3-dosya-veritabani-web/
├── 📂 hafta-2/
│   ├── 📂 ders-4-llm-giris/
│   ├── 📂 ders-5-python-ve-ollama/
│   ├── 📂 ders-6-istihbarat-guvenlik-etik/
│   └── 📂 ders-7-osint-araci/
└── 📄 README.md
```

> Dersler ilerledikçe klasörler dolacak. Repoyu ⭐ **yıldızlamayı** ve 👀 **takip etmeyi** unutma!

---

## ⚖️ Etik Uyarı

<div align="center">

> ### 🚨 Büyük güç, büyük sorumluluk getirir.

</div>

Bu eğitimde öğretilen OSINT teknikleri **yalnızca eğitim amaçlıdır** ve **yasal, etik sınırlar içinde** kullanılmalıdır.

- ✅ Yalnızca **herkese açık** bilgileri topla
- ✅ Sitelerin **kullanım koşullarına** ve `robots.txt` kurallarına uy
- ✅ **KVKK** ve ilgili mevzuata saygı göster
- ❌ Kişileri takip etme, taciz etme veya ifşa etme (doxxing)
- ❌ Yetkin olmadığın sistemlere erişmeye çalışma
- ❌ Sunuculara aşırı istek atarak zarar verme

Bu materyallerin kötüye kullanımından **kullanıcının kendisi sorumludur.**

---

## ❓ Sıkça Sorulan Sorular

<details>
<summary><b>Daha önce hiç kod yazmadım, katılabilir miyim?</b></summary>
<br/>
Kesinlikle! İlk hafta tamamen sıfırdan başlıyor. Tek ihtiyacın merak ve bir bilgisayar. 💻
</details>

<details>
<summary><b>LLM çalıştırmak için güçlü bir ekran kartı lazım mı?</b></summary>
<br/>
Hayır. Derste kullanacağımız `gemma3:4b` gibi küçük modeller (yaklaşık 3 GB) en az 8 GB RAM olan sıradan bir dizüstü bilgisayarda CPU ile de çalışır. Biraz yavaş olabilir ama iş görür. 🐢
</details>

<details>
<summary><b>OSINT yasal mı?</b></summary>
<br/>
Herkese açık bilgileri toplamak genellikle yasaldır. Ancak bu bilgileri <i>nasıl</i> topladığın ve <i>ne için</i> kullandığın çok önemli. 6. derste bu konuyu detaylıca konuşacağız.
</details>

<details>
<summary><b>Derse gelemezsem ne olur?</b></summary>
<br/>
Tüm içerikler bu repoya yüklenecek. Kaçırdığın dersi buradan takip edebilirsin. Ama canlı derslerin havası başka. 😉
</details>

---

## 🤝 Katkıda Bulun

Bir hata mı buldun? Daha iyi bir örnek mi aklına geldi?
**Issue** aç ya da **Pull Request** gönder. Her katkı değerli! 💙

---

## 👨‍🏫 Eğitmen

<table>
<tr>
<td width="150" align="center">
  <img src="https://github.com/oemerfaruk.png" width="120" style="border-radius:50%" alt="Ömer Faruk Aydın"/>
</td>
<td>

### Ömer Faruk Aydın
**AI Engineer · Systems Architect · Tech Lead** 📡

Gerçek dünya verisiyle çalışan yapay zekâ sistemleri kuruyor: Antarktika'daki GNSS alıcılarından canlı OSINT akışlarına kadar. YTÜ'de iyonosferi yapay zekâyla tahmin etmek üzerine yüksek lisans yapıyor, Deneyap Türkiye'de **100+ öğrenciye** mentorluk etti. Bu eğitimde yapacağımız aracın büyük kardeşi [**VectorOSINT**](https://github.com/oemerfaruk/vectorOSINT) ise **20+ canlı kaynağı yerel bir LLM ile** analiz ediyor. 🛰️

📻 Boş zamanlarında telsizle dünyayı dinliyor: **TA2KYT**

</td>
</tr>
</table>

<div align="center">

[![Website](https://img.shields.io/badge/oemerfaruk.dev-000000?style=for-the-badge&logo=googlechrome&logoColor=white)](https://oemerfaruk.dev)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/oemer-faruk-aydin/)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/oemerfaruk)
[![YouTube](https://img.shields.io/badge/YouTube-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://www.youtube.com/@oemerfarukdev)
[![X](https://img.shields.io/badge/@TA2KYT-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/TA2KYT)
[![Email](https://img.shields.io/badge/E--posta-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:oemerfarukaydin97@gmail.com)

<sub>Sorun mu var, proje fikrin mi var? Çekinme, yaz! ✉️</sub>

</div>

---

<div align="center">

**Erciyes Üniversitesi IEEE Student Branch • Computer Society** için hazırlandı 💙

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:3776AB,100:00629B&height=120&section=footer" width="100%"/>

</div>
