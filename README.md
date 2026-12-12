![AI-Sales-Engineering Banner](assets/banner.png)

# ⚙️ AI-Sales-Engineering: The Absolute Masterclass
### *Autonomous Architectures for High-Density B2B Sales Operations*

---

## 🌍 [TR] Proje Vizyonu ve Manifestosu
**AI-Sales-Engineering**, satış operasyonlarını bir "iletişim" problemi olmaktan çıkarıp bir **"veri ve makine mühendisliği"** disiplinine dönüştürmeyi amaçlayan bir açık kaynak ekosistemidir. Geleneksel Satış Geliştirme (SDR) dünyasının manuel, hata payı yüksek ve düşük ölçekli süreçlerini; LLM (Büyük Dil Modelleri) ve otonom ajanlarla ("Agentic AI") yeniden inşa ediyoruz.

### Neden Bu Depo?
Modern dünyada "soğuk ulaşım" (Cold Outreach) ölmekte değildir; sadece "düşük çözünürlüklü" iletişim ölmektedir. Bu rehber, **hiper-kişiselleştirme** ve **otonom veri zenginleştirme** boru hatları kurarak, bir tek mühendisin binlerce kişilik bir satış ekibinden daha efektif çalışmasını sağlamak için tasarlanmıştır.

## 🌍 [EN] Project Vision & Manifesto
**AI-Sales-Engineering** is an open-source ecosystem designed to move sales operations away from a "communication" problem toward a **"data and machine engineering"** discipline. We are rebuilding the manual, error-prone, and low-scale processes of the traditional SDR world with LLMs and autonomous agents ("Agentic AI").

### Why This Repository?
In the modern world, "Cold Outreach" is not dying; only "low-resolution" communication is. This guide is designed to empower a single engineer to work more effectively than a thousand-person sales team by building **hyper-personalization** and **autonomous data enrichment** pipelines.

---

## 📌 İçindekiler / Table of Contents
1.  [🧠 Kavramsal Mimari / Conceptual Architecture](docs/architecture.md)
2.  [🌊 Waterfall Enrichment / Veri Zenginleştirme](docs/waterfall-enrichment.md)
3.  [📊 ROI Modelleme / ROI Modeling](docs/roi_modeling.md)
4.  [🔄 Otonom İş Akışları / Autonomous Workflows](#-otonom-iş-akışları-autonomous-workflows)
5.  [🛡 Local LLM & Privacy / Gizlilik](docs/local-llm-sales.md)
6.  [🎯 Prompt Mühendisliği / Prompt Engineering](prompts/system-prompts.md)
7.  [⚙️ Python Araçları / Python Tooling](#-python-araçları-python-tooling)
8.  [🛡 Etik ve Güvenlik / Ethics & Security](#-etik-ve-güvenlik-ethics--security)

---

## 🧠 Kavramsal Mimari / Conceptual Architecture

### [TR] Otonom Satış Döngüsü
Geleneksel satışın aksine, AI-Sales-Engineering sistemleri sürekli bir geri besleme döngüsü (Feedback Loop) içinde çalışır. Mekanizma basitçe şöyledir:
**Veri Kazıma -> Zenginleştirme -> Karar Verme -> Üretim -> Dağıtım -> Analiz.**

### [EN] Autonomous Sales Loop
Unlike traditional sales, AI-Sales-Engineering systems operate in a continuous feedback loop. The mechanism is simple:
**Scraping -> Enrichment -> Decision Making -> Generation -> Distribution -> Analysis.**

```mermaid
graph LR
    A[Scraping/Trigger] --> B[Data Enrichment]
    B --> C{LLM Brain}
    C -->|Interested| D[Personalized Email]
    C -->|Irrelevant| E[Archive]
    D --> F[Sequence/Instantly]
    F --> G[Analysis/Optimization]
    G --> A
```

---

## 📊 AI Sales Matrisi / The AI Sales Matrix

| Özellik (Feature) | Geleneksel (Traditional) | AI-Destekli (AI-Assisted) | Otonom (Agentic AI) |
| :--- | :--- | :--- | :--- |
| **Kişiselleştirme** | Manuel (Yavaş) | Şablon Değişkenleri | Hiper-Bağlamsal (LLM) |
| **Veri Kaynağı** | Statik DB (Excel) | API Çekimi | Dinamik Web Scraping |
| **Ölçek** | Kişi Başı 50/gün | Kişi Başı 500/gün | Limitsiz (7/24) |
| **Hata Payı** | İnsan Kaynaklı | Teknik Entegrasyon | Kendi Kendine Düzeltme |
| **Maliyet** | Yüksek Ops | Orta (Yazılım) | Düşük (Token Bazlı) |

---

## 🛠 Teknik İstif / The Technical Stack

### 1. Veri Boru Hatları (Data Pipelines)
- **Clay:** "Waterfall Enrichment" için vazgeçilmezdir. Birden fazla veri kaynağını (Apollo, Hunter, LinkedIn) tek potada eritir.
- **Scraper.ai / Browse.ai:** Web sitelerindeki yapılandırılmamış verileri (Haberler, Finansal Raporlar) API'ye dönüştürür.

### 2. Karar Mekanizması (LLM Orchestration)
- **Anthropic Claude 3.5 Sonnet:** Teknik ve bağlamsal yazım için en iyi performansı gösterir.
- **OpenAI GPT-4o:** Veri sınıflandırma ve JSON çıktı almak için endüstri standardıdır.

### 3. Otomasyon (The Glue)
- **n8n:** Açık kaynaklı olması ve self-hosted çalışabilmesi sayesinde verinin gizliliğini sağlar.
- **Python:** Özel scrapers ve ROI hesaplayıcılar için arka plandaki motor.

---

## 🔄 Otonom İş Akışları / Autonomous Workflows
Gelişmiş n8n şablonları (`workflows/` dizini altında):

- **[ICP Scoring Engine](workflows/icp-scoring-engine.json):** Gelen leadleri ICP kriterlerine göre otonom olarak puanlar.
- **[Response Handler](workflows/autonomous-followup-handler.json):** Gelen yanıtları sınıflandırır ve aksiyon alır (Claude 3.5 Sonnet).
- **[LinkedIn Outreach](workflows/linkedin-trigger-outreach.json):** Tetikleyici bazlı LinkedIn otomasyonu.
- **[Inbound Classifier](workflows/inbound-classifier.json):** Sıcak/Soğuk lead sınıflandırması.

---

## ⚙️ Python Araçları / Python Tooling
Bu depo, satış mühendisliği süreçlerini otomatize eden yardımcı Python araçlarını içerir:

- **[Lead Validator](tools/lead_validator.py):** E-posta sözdizimi ve MX kaydı doğrulaması.
- **[Data Cleaner](tools/data_cleaner.py):** LinkedIn verilerini LLM bağlamına uygun hale getirmek için temizleme aracı (PhD, MBA, Emoji temizliği).
- **[ROI Simulator](tools/simulator.py):** AI-driven satışın geleneksel yöntemlere göre maliyet avantajını hesaplar.

---

## 🎯 Prompt Mühendisliği / Prompt Engineering
Bu depodaki prompts (`prompts/system-prompts.md`) sadece metin yazmak için değil, **karar vermek** içindir.

- **[System Prompts](prompts/system-prompts.md):** Karar verici ve sınıflandırıcı ajanlar için sistem talimatları.
- **[Outreach Templates](prompts/outreach-templates.md):** Persona bazlı (Founder, Engineer) hiper-bağlamsal mesaj şablonları.

---

## ⚙️ Kurulum ve Gereksinimler / Setup & Requirements

```bash
# 1. Klonlama / Cloning
git clone https://github.com/arch-yunus/AI-Sales-Engineering.git
cd AI-Sales-Engineering

# 2. Ortam Değişkenleri / Environment Variables
cp .env.example .env

# 3. Bağımlılıklar / Dependencies
pip install -r requirements.txt
```

### Tavsiye Edilen Strateji
Lokal n8n kurulumu yaparak, `workflows/` altındaki JSON şablonlarını içe aktarın (Import). Her workflow'un başında bir `Set` node'u ile API anahtarlarınızı bağlayın.

---

## 🛡 Etik ve Güvenlik / Ethics & Security
- **Spam Kontrolü:** AI asla "spam" üretmemelidir. Hedefimiz 10.000 kişiye alakasız mail atmak değil, 100 doğru kişiye 100 doğru kelimeyle ulaşmaktır.
- **KVKK/GDPR:** Avrupa ve Türkiye operasyonlarında PII verilerinin LLM'lere anonim gönderilmesi zorunludur.

---

## 🤝 Katkıda Bulunma / Contributing
Bu depo canlı bir organizmadır. Yeni mimariler, n8n JSON'ları veya prompt şablonları için Pull Request açmaktan çekinmeyin!

---

*“Mühendislik, sorunları çözme sanatıdır. Satış ise doğru sorunu bulma sanatı. AI-Sales-Engineering ikisinin kesişimidir.”*

---

<!-- ARAT-DYNAMICS-BRAND -->
<div align="center">

<a href="https://github.com/ARAT-DYNAMICS">
  <img src="https://img.shields.io/badge/ARAT_DYNAMICS-ENGINEERING%20%26%20OPEN%20SOURCE-0B1F3A?style=for-the-badge" alt="Arat Dynamics" />
</a>

<br/><br/>

<img src="https://img.shields.io/badge/PROJECT%20FOCUS-YAPAY%20ZEKA-163A5F?style=for-the-badge" alt="Project focus: YAPAY ZEKA" />
<img src="https://img.shields.io/badge/OPEN%20SOURCE-ARAT%20DYNAMICS-8B6F47?style=for-the-badge" alt="Open source by Arat Dynamics" />

<br/><br/>

<sub><strong>BUILDING WHAT COMES NEXT</strong></sub><br/>
<sub>Designed &amp; engineered by</sub><br/>
<a href="https://github.com/ARAT-DYNAMICS"><strong>Arat Dynamics</strong></a>
&nbsp;&middot;&nbsp;
<strong>Bahattin Yunus ÇETİN</strong>

</div>
<!-- /ARAT-DYNAMICS-BRAND -->
