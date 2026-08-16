import sqlite3
from database.db import DB_PATH
from database.security import hash_password

def add_new_user(full_name: str, raw_password: str):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Kullanıcı var mı kontrol et
    cursor.execute("SELECT id FROM users WHERE full_name = ?", (full_name.strip(),))
    if cursor.fetchone():
        print(f" Hata: '{full_name}' adında bir kullanıcı zaten var!")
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
    print(f" Başarılı: '{full_name}' kullanıcısı güvenli bir şekilde eklendi!")

if __name__ == '__main__':
    # Buraya kendi adını ve belirlemek istediğin şifreyi yazabilirsin:
    add_new_user("Pelinsu Sağlam", "123456")
