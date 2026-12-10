import os
import psycopg2
from dotenv import load_dotenv

# Загружаем переменные
load_dotenv()

print("--- Проверка настроек ---")
print("DB_NAME:", os.getenv("DB_NAME"))
print("DB_USER:", os.getenv("DB_USER"))
print("DB_PASSWORD:", os.getenv("DB_PASSWORD")) # Выведет пароль, чтобы ты убедился, что он прочитался

print("\n--- Попытка подключения ---")
try:
    conn = psycopg2.connect(
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host="localhost",
        port="5432"
    )
    print("✅ ПОДКЛЮЧЕНИЕ УСПЕШНО!")
    
    # Проверим, читаются ли данные
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM products;")
    count = cur.fetchone()[0]
    print(f"В базе данных найдено товаров: {count}")
    
    cur.close()
    conn.close()
except Exception as e:
    print("❌ ОШИБКА ПОДКЛЮЧЕНИЯ:")
    print(e)