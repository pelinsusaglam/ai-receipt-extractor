# 🧾 Receipt Extraction AI (Fiş & Fatura Okuma Uygulaması)

Yapay zekâ (Google Gemini 3.1 Flash-Lite) ve FastAPI altyapısı kullanılarak geliştirilmiş, yüklenen fiş/fatura görsellerindeki mağaza adı, tarih, fiş numarası, KDV, toplam tutar ve kalem kalem ürün detaylarını otomatik ayıran ve veritabanında saklayan modern bir web uygulamasıdır.

---

## ✨ Özellikler

- **AI Fiş Analizi:** Fiş görsellerini Google Gemini AI SDK ile saniyeler içinde analiz eder.
- **Kalem Kalem Ürün Çıkarımı:** Ürün adı, KDV oranı ve birim fiyatı otomatik tabloya dönüştürür.
- **Dinamik Para Birimi Desteği:** Fiş üzerindeki para birimini (₺, $, €, TRY vb.) otomatik tespit eder.
- **Güvenli API Key Saklama:** Gemini API anahtarlarını SQLite veritabanında AES-128 (Fernet) ile şifrelenmiş olarak saklar.
- **Geçmiş Belgeler & Sayfalama:** Kaydedilen fişleri veritabanından çekip dinamik sayfalamalı tabloda listeler.
- **Buzlu Cam (Glassmorphism) Pop-up:** Tıklanan fişin orijinal görselini ve ürün detaylarını şık bir modal penceresinde gösterir.

---

## 🛠️ Teknolojiler

- **Backend:** Python 3.10+, FastAPI, Uvicorn, SQLite3, Cryptography (Fernet)
- **AI Integration:** Google GenAI SDK (`gemini-3.1-flash-lite`), Pillow (PIL)
- **Frontend:** HTML5, Vanilla CSS3 (Custom Design System, Flexbox, Grid), JavaScript (ES6+ Fetch API)

---

## 🚀 Başka Bir Bilgisayarda Kurulum ve Çalıştırma Adımları

Projeyi sıfırdan başka bir bilgisayarda çalıştırmak için aşağıdaki adımları sırasıyla uygulayabilirsiniz:

### 1️⃣ Projeyi Klonlayın

Terminali veya Komut Satırını açıp projeyi bilgisayarınıza indirin:

```bash
git clone https://github.com/pelinsusaglam/ReceiptExtraction.git
cd ReceiptExtraction
```

---

### 2️⃣ Sanal Ortam (Virtual Environment) Oluşturun ve Aktifleştirin

**macOS / Linux için:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows için (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

---

### 3️⃣ Gerekli Paketi Yükleyin

`requirements.txt` dosyasındaki tüm bağımlılıkları tek komutla yükleyin:

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Gemini API Key'inizi Kaydedin

Projede Gemini API key'iniz güvenli bir şekilde şifrelenerek veritabanına kaydedilir.

Terminalde sanal ortamınız aktifken şu komutu çalıştırarak API anahtarınızı tanımlayın (Kendi Google Gemini API anahtarınızı yazın):

```bash
python -c "from database.security import save_api_key; save_api_key('GEMINI_API_KEY', 'SİZİN_GEMINI_API_KEY_INIZ')"
```

---

### 5️⃣ Sunucuyu Başlatın

FastAPI backend sunucusunu başlatın:

```bash
uvicorn routers.app:app --reload
```

---

### 6️⃣ Uygulamayı Açın

Tarayıcınızı açın ve şu adrese gidin:

👉 **[http://127.0.0.1:8000](http://127.0.0.1:8000)**

---

## 📂 Proje Dizin Yapısı

```text
ReceiptExtraction/
├── database/
│   ├── db.py               # SQLite tablo şemaları ve bağlantı yönetimi
│   └── security.py         # Fernet AES-128 API Key şifreleme ve okuma
├── services/
│   └── gemini_service.py   # Gemini AI SDK görsel analiz servisi
├── routers/
│   └── app.py              # FastAPI endpoint routeları & statik dosya sunumu
├── static/
│   ├── index.html          # SPA Ana Arayüz Tasarımı
│   ├── css/
│   │   └── style.css       # Tasarım sistemi, tablo ve modal stilleri
│   └── js/
│       └── script.js       # DOM olayları, Fetch API & dinamik tablo çizimi
├── images/                 # Fiş görselleri klasörü
├── requirements.txt        # Python bağımlılık listesi
├── .gitignore              # Git tarafından takip edilmeyecek dosyalar
└── README.md               # Proje açıklama ve kurulum dokümanı
```
