import sqlite3 
from cryptography.fernet import Fernet
import hashlib
import os

from database.db import DB_PATH

SECRET_KEY = os.environ.get(
    "FERNET_SECRET_KEY",
    "uF8w1S9hZqR4kP2xX7vN3mQ6tY8uI1oP0aS3dF6gH9j=",
).encode()

cipher = Fernet(SECRET_KEY)

def save_api_key(key_name, raw_api_key):
    encrypted_bytes = cipher.encrypt(raw_api_key.encode())
    encrypted_str = encrypted_bytes.decode()

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute('''
    INSERT OR REPLACE INTO settings (key_name, encrypted_value)
    VALUES (?, ?)
    ''', (key_name, encrypted_str))
    
    conn.commit()
    conn.close()
    print(f"'{key_name}' veritabanına kaydedildi.")

def get_api_key(key_name):
    conn = sqlite3.connect(DB_PATH)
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

def hash_password(password: str) -> str:
    salt = os.urandom(16)
    pwd_hash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    return salt.hex() + ':' + pwd_hash.hex()

def verify_password(stored_password_hash: str, provided_password: str) -> bool:
    try: 
        salt_hex, pwd_hash_hex = stored_password_hash.split(":")
        salt = bytes.fromhex(salt_hex)
        new_hash = hashlib.pbkdf2_hmac('sha256', provided_password.encode('utf-8'), salt, 100000)
        return new_hash.hex() == pwd_hash_hex
    except Exception:
        return False