import json
import os
from PIL import Image
from google import genai
from database.security import get_api_key

def analyze_receipt_image(image_path):
    api_key = os.environ.get("GEMINI_API_KEY") or get_api_key('GEMINI_API_KEY')
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in environment or database")

    client = genai.Client(api_key=api_key)
    img = Image.open(image_path)

    prompt = """
    Bu fiş/fatura görselini incele ve bilgileri SADECE geçerli bir JSON formatında döndür.
    JSON yapısı tam olarak şu şekilde olmalı:
    {
        "company_name": "Şirket/Mağaza Adı",
        "receipt_date": "YYYY-MM-DD",
        "receipt_no": "Fiş Numarası",
        "total_tax": 0.0,
        "total_amount": 0.0,
        "currency_unit": "Fişteki para birimi sembolü (örneğin ₺, $, €, TRY)",
        "items": [
            {
                "product_name": "Ürün Adı",
                "unit_vat": 20.0,
                "unit_price": 0.0
            }
        ]
    }
    Ekstra hiçbir açıklama yazısı yazma. Sadece ham JSON ver.
    """

    response = client.models.generate_content(
        model='gemini-3.1-flash-lite',
        contents=[img, prompt]
    )

    text_content = response.text.strip()
    if text_content.startswith("```json"):
        text_content = text_content.replace("```json", "").replace("```", "").strip()
    return json.loads(text_content)