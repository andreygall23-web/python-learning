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

cur = conn.cursor()
cur.execute(
    "INSERT INTO products (name, price,is_perishable) VALUES (%s, %s, %s);",
    ("Кефир", 90.50, True)
)

cur.execute(
"UPDATE products SET price = %s WHERE name = %s;",
(200.00, "Сыр")
)

conn.commit()
print("Данные обновлены")
cur.close()
conn.close()