import argparse
import getpass
import sqlite3
from database.db import DB_PATH, init_db
from database.security import hash_password

def add_new_user(full_name: str, raw_password: str):
    init_db()
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Kullanıcı var mı kontrol et
    cursor.execute("SELECT id FROM users WHERE full_name = ?", (full_name.strip(),))
    if cursor.fetchone():
        print(f"Hata: '{full_name}' adında bir kullanıcı zaten var!")
        conn.close()
        return

    # Şifreyi güvenli şekilde hash'le
    hashed_pwd = hash_password(raw_password)

    # DB'ye kaydet
    cursor.execute(
        "INSERT INTO users (full_name, password) VALUES (?, ?)",
        (full_name.strip(), hashed_pwd)
    )
    conn.commit()
    conn.close()
    print(f"Başarılı: '{full_name}' kullanıcısı güvenli bir şekilde eklendi!")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Yeni kullanıcı oluştur")
    parser.add_argument("--name", help="Kullanıcının ad soyadı")
    parser.add_argument("--password", help="Kullanıcı şifresi")
    args = parser.parse_args()

    full_name = args.name or input("Ad Soyad: ").strip()
    raw_password = args.password or getpass.getpass("Şifre: ")
    add_new_user(full_name, raw_password)
