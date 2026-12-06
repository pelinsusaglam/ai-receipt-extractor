# 🧾 AI Receipt Extractor

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110%2B-009688?logo=fastapi&logoColor=white)
![Gemini AI](https://img.shields.io/badge/Google%20Gemini-3.1%20Flash--Lite-4285F4?logo=googlegemini&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-3-003B57?logo=sqlite&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

**AI Receipt Extractor** is a full-stack web application that analyzes uploaded receipt and invoice images using **Google Gemini 3.1 Flash-Lite** multimodal AI. It automatically extracts the merchant name, date, receipt number, tax, total amount, and line-item product details into structured JSON, and stores verified records in SQLite with user authentication.

---

## ✨ Key Features

- **AI-Powered Visual Extraction:** Parses receipt and invoice images into structured data in seconds using the Google GenAI SDK (`gemini-3.1-flash-lite`).
- **Line-Item & Tax Breakdown:** Automatically extracts each product's name, VAT rate, and unit price into an editable table.
- **Dynamic Currency Detection:** Automatically detects the currency symbol on the receipt (`₺`, `$`, `€`, `TRY`, etc.).
- **Human-in-the-Loop Confirmation:** Allows users to review and confirm AI-extracted fields before saving them to the database.
- **Secure Authentication & Key Management:**
  - User passwords are hashed with PBKDF2-HMAC-SHA256 and a random salt.
  - The Gemini API key can be provided via environment variable (`GEMINI_API_KEY`) or stored in SQLite encrypted with **Fernet (AES-128)**.
- **Document History & Glassmorphism UI:** Saved receipts are listed in a paginated table; clicking any entry opens a modal with the original receipt image and line-item details.
- **Mobile Camera Capture:** Supports capturing and uploading receipt photos directly from mobile and tablet cameras.

---

## 📸 Sample Output

### 1. API Response (`POST /api/analyze`)

Structured JSON output returned by the API when a supermarket receipt image is uploaded:

```json
{
  "status": "success",
  "temp_path": "images/temp_market_receipt.jpg",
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

### 2. Rendered Summary & Line Items

| Field | Value |
| :--- | :--- |
| **Merchant / Store** | MİGROS TİCARET A.Ş. |
| **Date** | 2026-11-18 |
| **Receipt No** | 0048 |
| **Total Tax** | 34.55 ₺ |
| **Total Amount** | 380.00 ₺ |

| Product Name | VAT Rate (%) | Unit Price |
| :--- | :---: | :---: |
| SÜTAŞ TAM YAĞLI SÜT 1L | 1% | 42.50 ₺ |
| BARILLA SPAGHETTI 500G | 1% | 39.90 ₺ |
| LAVAZZA CREMA E GUSTO 250G | 20% | 198.00 ₺ |
| FAIRY BULAŞIK DETERJANI 650ML | 20% | 99.60 ₺ |

---

## 🛠️ Tech Stack

- **Backend:** Python 3.10+, FastAPI, Uvicorn, SQLite3, Cryptography (Fernet)
- **AI / Vision:** Google GenAI SDK (`gemini-3.1-flash-lite`), Pillow (PIL)
- **Frontend:** HTML5, CSS3 (Custom Design System, Flexbox, Grid, Glassmorphism), Vanilla JavaScript (ES6+ Fetch API)

---

## 🔌 API Endpoints

| Method | Path | Description |
| :--- | :--- | :--- |
| `POST` | `/api/register` | Register a new user |
| `POST` | `/api/login` | Authenticate an existing user |
| `POST` | `/api/analyze` | Analyze an uploaded receipt image with Gemini AI |
| `POST` | `/api/confirm-receipt` | Save the confirmed receipt and line items to SQLite |
| `GET` | `/api/receipts` | List all saved receipts |
| `GET` | `/api/receipt/{receipt_id}` | Get receipt details and line items by ID |

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/pelinsusaglam/ai-receipt-extractor.git
cd ai-receipt-extractor
```

### 2. Create a Virtual Environment and Install Dependencies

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

### 3. Configure Your Gemini API Key

Set it as an environment variable:
```bash
export GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
```

Or store it encrypted with AES-128 (Fernet) in the SQLite database:
```bash
python -c "from database.db import init_db; from database.security import save_api_key; init_db(); save_api_key('GEMINI_API_KEY', 'YOUR_GEMINI_API_KEY')"
```

### 4. Create a User (Optional)

You can register through the web UI or create a user via the CLI:
```bash
python create_user.py --name "Full Name" --password "strong_password"
```

### 5. Run the Server

```bash
uvicorn routers.app:app --reload
```

Open **[http://127.0.0.1:8000](http://127.0.0.1:8000)** in your browser.

---

## 📂 Project Structure

```text
ai-receipt-extractor/
├── database/
│   ├── db.py               # SQLite schema and connection management
│   └── security.py         # Fernet AES-128 key encryption & PBKDF2 password hashing
├── services/
│   └── gemini_service.py   # Google Gemini AI receipt vision service
├── routers/
│   └── app.py              # FastAPI routes and static file serving
├── static/
│   ├── index.html          # Main SPA interface
│   ├── css/style.css       # Design system, table, and modal styles
│   └── js/script.js        # Fetch API integration and dynamic DOM rendering
├── images/                 # Uploaded receipt images
├── create_user.py          # CLI user creation utility
├── requirements.txt        # Python dependencies
├── LICENSE                 # MIT License
└── README.md               # Project documentation
```

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).
