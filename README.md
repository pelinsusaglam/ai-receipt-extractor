# 🧾 AI Receipt Extractor (Fiş & Fatura Analiz Uygulaması)

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110%2B-009688?logo=fastapi&logoColor=white)
![Gemini AI](https://img.shields.io/badge/Google%20Gemini-3.1%20Flash--Lite-4285F4?logo=googlegemini&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-3-003B57?logo=sqlite&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

**AI Receipt Extractor**, yüklenen fiş ve fatura görsellerini **Google Gemini 3.1 Flash-Lite** çok modlu (multimodal) yapay zekâ modeliyle analiz ederek mağaza adı, tarih, fiş numarası, KDV, toplam tutar ve kalem bazlı ürün detaylarını yapılandırılmış JSON formatında çıkaran, kullanıcı doğrulamalı tam kapsamlı (full-stack) bir web uygulamasıdır.

---

## ✨ Öne Çıkan Özellikler

- **Yapay Zekâ Destekli Görsel Analiz:** Fiş ve fatura görsellerini Google GenAI SDK (`gemini-3.1-flash-lite`) ile saniyeler içinde yapılandırılmış veriye dönüştürür.
- **Kalem Bazlı Ürün & KDV Çıkarımı:** Her bir ürünün adını, KDV oranını ve birim fiyatını otomatik olarak ayrıştırıp düzenlenebilir tabloya aktarır.
- **Dinamik Para Birimi Algılama:** Fiş üzerindeki para birimini (`₺`, `$`, `€`, `TRY` vb.) otomatik olarak tespit eder.
- **Onay & Düzenleme Akışı:** AI tarafından çıkarılan veriler veritabanına kaydedilmeden önce kullanıcı tarafından incelenebilir ve onaylanabilir.
- **Güvenli Kimlik Doğrulama & API Anahtarı Yönetimi:**
  - Kullanıcı şifreleri PBKDF2-HMAC-SHA256 ve rastgele salt ile hash'lenir.
  - Gemini API anahtarı ortam değişkeni (`GEMINI_API_KEY`) üzerinden veya SQLite veritabanında **Fernet (AES-128)** şifrelemesiyle saklanır.
- **Geçmiş Belgeler & Glassmorphism Arayüz:** Kaydedilen fişler sayfalamalı tabloda listelenir; seçilen fişin orijinal görseli ve ürün detayları modal pencerede görüntülenir.
- **Mobil Kamera Desteği:** Mobil ve tablet cihazlardan doğrudan kamera ile fiş fotoğrafı çekip yükleme desteği sunar.

---

## 📸 Örnek Çıktı (Sample Output)

### 1. API Yanıtı (`POST /api/analyze`)

Bir market fişi görseli yüklendiğinde modelin ürettiği ve API'nin döndürdüğü yapılandırılmış JSON çıktısı:

```json
{
  "status": "success",
  "temp_path": "images/temp_market_fisi.jpg",
  "data": {
    "company_name": "MİGROS TİCARET A.Ş.",
    "receipt_date": "2026-11-18",
    "receipt_no": "0048",
    "total_tax": 34.55,
    "total_amount": 380.00,
    "currency_unit": "₺",
    "items": [
      {
        "product_name": "SÜTAŞ TAM YAĞLI SÜT 1L",
        "unit_vat": 1.0,
        "unit_price": 42.50
      },
      {
        "product_name": "BARILLA SPAGHETTI 500G",
        "unit_vat": 1.0,
        "unit_price": 39.90
      },
      {
        "product_name": "LAVAZZA CREMA E GUSTO 250G",
        "unit_vat": 20.0,
        "unit_price": 198.00
      },
      {
        "product_name": "FAIRY BULAŞIK DETERJANI 650ML",
        "unit_vat": 20.0,
        "unit_price": 99.60
      }
    ]
  }
}
```

### 2. Arayüzde Oluşturulan Özet Tablo

| Alan | Değer |
| :--- | :--- |
| **Mağaza / Şirket** | MİGROS TİCARET A.Ş. |
| **Tarih** | 2026-11-18 |
| **Fiş No** | 0048 |
| **Toplam KDV** | 34.55 ₺ |
| **Genel Toplam** | 380.00 ₺ |

| Ürün Adı | KDV Oranı (%) | Birim Fiyat |
| :--- | :---: | :---: |
| SÜTAŞ TAM YAĞLI SÜT 1L | %1 | 42.50 ₺ |
| BARILLA SPAGHETTI 500G | %1 | 39.90 ₺ |
| LAVAZZA CREMA E GUSTO 250G | %20 | 198.00 ₺ |
| FAIRY BULAŞIK DETERJANI 650ML | %20 | 99.60 ₺ |

---

## 🛠️ Teknoloji Yığını

- **Backend:** Python 3.10+, FastAPI, Uvicorn, SQLite3, Cryptography (Fernet)
- **AI / Vision:** Google GenAI SDK (`gemini-3.1-flash-lite`), Pillow (PIL)
- **Frontend:** HTML5, CSS3 (Custom Design System, Flexbox, Grid, Glassmorphism), Vanilla JavaScript (ES6+ Fetch API)

---

## 🔌 API Uç Noktaları (Endpoints)

| Metod | Yol | Açıklama |
| :--- | :--- | :--- |
| `POST` | `/api/register` | Yeni kullanıcı kaydı oluşturur |
| `POST` | `/api/login` | Kullanıcı girişi yapar |
| `POST` | `/api/analyze` | Yüklenen fiş görselini Gemini AI ile analiz eder |
| `POST` | `/api/confirm-receipt` | Onaylanan fiş ve ürün kalemlerini veritabanına kaydeder |
| `GET` | `/api/receipts` | Kayıtlı tüm fişleri listeler |
| `GET` | `/api/receipt/{receipt_id}` | Seçilen fişin detaylarını ve ürün kalemlerini döndürür |

---

## 🚀 Kurulum ve Çalıştırma

### 1. Depoyu Klonlayın

```bash
git clone https://github.com/pelinsusaglam/ai-receipt-extractor.git
cd ai-receipt-extractor
```

### 2. Sanal Ortam Oluşturun ve Bağımlılıkları Yükleyin

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 3. Gemini API Anahtarını Tanımlayın

Ortam değişkeni olarak tanımlayabilirsiniz:
```bash
export GEMINI_API_KEY="SIZIN_GEMINI_API_KEYINIZ"
```

Veya AES-128 (Fernet) ile şifrelenmiş olarak SQLite veritabanına kaydedebilirsiniz:
```bash
python -c "from database.db import init_db; from database.security import save_api_key; init_db(); save_api_key('GEMINI_API_KEY', 'SIZIN_GEMINI_API_KEYINIZ')"
```

### 4. Kullanıcı Oluşturun (İsteğe Bağlı)

Arayüzdeki kayıt ekranını kullanabilir veya CLI üzerinden kullanıcı ekleyebilirsiniz:
```bash
python create_user.py --name "Ad Soyad" --password "guclu_sifre"
```

### 5. Uygulamayı Başlatın

```bash
uvicorn routers.app:app --reload
```

Tarayıcıdan **[http://127.0.0.1:8000](http://127.0.0.1:8000)** adresine giderek uygulamayı kullanabilirsiniz.

---

## 📂 Proje Dizin Yapısı

```text
ai-receipt-extractor/
├── database/
│   ├── db.py               # SQLite tablo şemaları ve bağlantı yönetimi
│   └── security.py         # Fernet AES-128 API Key şifreleme & PBKDF2 parola doğrulama
├── services/
│   └── gemini_service.py   # Google Gemini AI görsel analiz servisi
├── routers/
│   └── app.py              # FastAPI endpoint'leri ve statik dosya sunumu
├── static/
│   ├── index.html          # SPA Ana Arayüz
│   ├── css/style.css       # Tasarım sistemi, tablo ve modal stilleri
│   └── js/script.js        # Fetch API entegrasyonu ve dinamik DOM yönetimi
├── images/                 # Yüklenen fiş görselleri
├── create_user.py          # CLI kullanıcı oluşturma aracı
├── requirements.txt        # Python bağımlılıkları
├── LICENSE                 # MIT Lisansı
└── README.md               # Proje dokümantasyonu
```

---

## 📄 Lisans

Bu proje [MIT Lisansı](LICENSE) altında lisanslanmıştır.
