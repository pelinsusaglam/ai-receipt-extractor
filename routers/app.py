import json
import os
import shutil
import sqlite3
from fastapi import FastAPI, File, UploadFile, Form
from fastapi.staticfiles import StaticFiles
from database.db import init_db, DB_PATH
from services.gemini_service import analyze_receipt_image
from pydantic import BaseModel
from database.security import hash_password, verify_password



app = FastAPI()

class RegisterRequest(BaseModel):
    full_name: str
    password: str

class LoginRequest(BaseModel):
    full_name: str
    password: str

init_db()

UPLOAD_DIR = "images"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/api/upload")
async def upload_receipt(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO receipts (image_path)
        VALUES (?)
''', (file_path,))

    conn.commit()
    conn.close()

    return {"status": "success", "image_path": file_path}

@app.post("/api/analyze")
async def analyze_receipt(file: UploadFile = File(...)):
    temp_path = os.path.join(UPLOAD_DIR, f"temp_{file.filename}")
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        extracted_data = analyze_receipt_image(temp_path)
        
        return {
            "status": "success",
            "temp_path": temp_path,
            "data": extracted_data
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}

@app.post("/api/confirm-receipt")
async def confirm_receipt(
    file: UploadFile = File(...),
    receipt_data: str = Form(...)
):
    data = json.loads(receipt_data)
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO receipts (company_name, receipt_date, receipt_no, total_tax, total_amount, currency_unit, image_path)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (
        data.get("company_name"),
        data.get("receipt_date"),
        data.get("receipt_no"),
        data.get("total_tax"),
        data.get("total_amount"),
        data.get("currency_unit", "₺"),
        file_path
    ))
    
    receipt_id = cursor.lastrowid 
    items = data.get("items", [])
    for item in items:
        cursor.execute('''
            INSERT INTO receipt_items (receipt_id, product_name, unit_vat, unit_price)
            VALUES (?, ?, ?, ?)
        ''', (
            receipt_id,
            item.get("product_name"),
            item.get("unit_vat"),
            item.get("unit_price")
        ))
    conn.commit()
    conn.close()
    return {"status": "success", "message": "Fiş ve tüm ürünler başarıyla kaydedildi!"}

@app.get("/api/receipts")
async def get_receipts():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('''
        SELECT id, company_name, receipt_date, receipt_no, total_tax, total_amount, currency_unit, image_path, created_at
        FROM receipts
        ORDER BY created_at DESC
    ''')

    rows = cursor.fetchall()
    conn.close()

    receipts_list = [dict(row) for row in rows]
    return {"status": "success", "receipts": receipts_list}

@app.get("/api/receipt/{receipt_id}")
async def get_receipt_detail(receipt_id: int):
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute('''
        SELECT id, company_name, receipt_date, receipt_no, total_tax, total_amount, currency_unit, image_path, created_at
        FROM receipts
        WHERE id = ?
    ''', (receipt_id,))
    receipt = cursor.fetchone()

    if not receipt:
        conn.close()
        return {"status": "error", "message": "Fiş bulunamadı!"}
    cursor.execute('''
        SELECT product_name, unit_vat, unit_price
        FROM receipt_items
        WHERE receipt_id = ?
    ''', (receipt_id,))
    items = cursor.fetchall()
    conn.close()
    return {
        "status": "success",
        "receipt": dict(receipt),
        "items": [dict(item) for item in items]
    }

@app.post("/api/register")
async def register(req: RegisterRequest):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT id FROM users WHERE full_name= ?", (req.full_name.strip(),))
    if cursor.fetchone():
        conn.close()
        return {"status": "error", "message": "Kullanıcı zaten kayıtlı"}
    
    hashed_pwd = hash_password(req.password)

    cursor.execute(
        "INSERT INTO users (full_name, password) VALUES (?, ?)",
        (req.full_name.strip(), hashed_pwd)
    )
    conn.commit()
    conn.close()
    return {"status": "success", "message": "Kayıt başarıyla oluşturuldu!"}

@app.post("/api/login")
async def login(req: LoginRequest):
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE full_name = ?", (req.full_name.strip(),))
    user = cursor.fetchone()
    conn.close()
    if not user:
        return {"status": "error", "message": "Kullanıcı bulunamadı veya şifre hatalı!"}
    if not verify_password(user["password"], req.password):
        return {"status": "error", "message": "Kullanıcı bulunamadı veya şifre hatalı!"}
    full_name = user["full_name"]
    first_name = full_name.split()[0] if full_name else full_name
    return {
        "status": "success",
        "message": "Giriş başarılı!",
        "user": {
            "id": user["id"],
            "full_name": full_name,
            "first_name": first_name
        }
    }

app.mount("/images", StaticFiles(directory="images"), name="images")
app.mount("/", StaticFiles(directory="static", html=True), name="static")

