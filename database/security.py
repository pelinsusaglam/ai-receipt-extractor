import sqlite3 
from cryptography.fernet import Fernet

SECRET_KEY = b'uF8w1S9hZqR4kP2xX7vN3mQ6tY8uI1oP0aS3dF6gH9j='

cipher = Fernet(SECRET_KEY)

def save_api_key(key_name, raw_api_key):
    encrypted_bytes = cipher.encrypt(raw_api_key.encode())
    encrypted_str = encrypted_bytes.decode()

    conn = sqlite3.connect('receipts.db')
    cursor = conn.cursor()

    cursor.execute('''
    INSERT OR REPLACE INTO settings (key_name, encrypted_value)
    VALUES (?, ?)
    ''', (key_name, encrypted_str))
    
    conn.commit()
    conn.close()
    print(f"'{key_name} veritabanına kaydedildi.")

def get_api_key(key_name):
    conn = sqlite3.connect('receipts.db')
    cursor = conn.cursor()
    cursor.execute('SELECT encrypted_value FROM settings WHERE key_name = ?', (key_name,))
    result = cursor.fetchone()
    conn.close()
    if result:
        encrypted_str = result[0]
        decrypted_bytes = cipher.decrypt(encrypted_str.encode())
        return decrypted_bytes.decode()
    else:
        return None