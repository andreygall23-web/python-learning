from pydantic import BaseModel
from fastapi import FastAPI
import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

conn = psycopg2.connect(
    dbname=os.getenv("DB_NAME"), user=os.getenv("DB_USER"), password=os.getenv("DB_PASSWORD"), host="localhost", port="5432"
)

# 2. Создаем курсор
cur = conn.cursor()

# 3. Выполняем запрос
cur.execute("SELECT name, price FROM products;")

# 4. Получаем результат (fetchall забирает все строки)
rows = cur.fetchall()
print(rows)