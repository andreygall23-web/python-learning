from pydantic import BaseModel
from fastapi import FastAPI
import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Привет, мир!"}


@app.get("/hello")
def say_hello():
    return {"greeting": "Hello from my API!"}

@app.get("/products/{product_id}")
def get_product(product_id: int):
    return {"product_id": product_id, "message": "Товар найден"}

@app.get("/books")
def int_books():
    return{"Война и мир", "Преступление и наказание", "Мастер и Маргарита"}

@app.get("/books/{books_id}")
def id_books(books_id: int):
    return{"id": books_id, "status": "Книга найдена"}

@app.get("/db_products")
def get_db_products():
    # 1. Подключаемся (как в Уроке 20)
    conn = psycopg2.connect(
        dbname=os.getenv("DB_NAME"), user=os.getenv("DB_USER"), password=os.getenv("DB_PASSWORD"), host="localhost", port="5432"
    )
    
    # 2. Создаем курсор (как в Уроке 20)
    cur = conn.cursor()
    
    # 3. Выполняем запрос (как в Уроке 20)
    cur.execute("SELECT name, price FROM products;")
    
    # 4. ПОЛУЧАЕМ ДАННЫЕ (как в Уроке 19)
    rows = cur.fetchall()
    
    # 5. Только ТЕПЕРЬ закрываем (как в Уроке 20)
    cur.close()
    conn.close()
    
    # 6. Создаем пустой список для ответа
    result = []
    
    # 7. Перебираем строки (как в Уроке 6 со списком задач)
    for row in rows:
        # 8. Добавляем словарь в список (как в Уроке 10 со списком словарей)
        result.append({"name": row[0], "price": float(row[1])})
        
    # 9. Возвращаем результат (FastAPI сам сделает из него JSON)
    return result

class ProductCreate(BaseModel):
    name: str
    price: float

@app.post("/add_product")
def add_product(product: ProductCreate):
    conn = psycopg2.connect(
            dbname=os.getenv("DB_NAME"), user=os.getenv("DB_USER"), password=os.getenv("DB_PASSWORD"), host="localhost", port="5432"
        )

    cur = conn.cursor()

    cur.execute(            
        "INSERT INTO products (name, price) VALUES (%s, %s);",
        (product.name, product.price)
    )
    conn.commit()
    cur.close()
    conn.close()

    return {"status": "success", "message": f"Товар {product.name} добавлен"}


@app.put("/products/{product_id}")
def update_product(product_id: int, product: ProductCreate):
    conn = psycopg2.connect(
                dbname=os.getenv("DB_NAME"), user=os.getenv("DB_USER"), password=os.getenv("DB_PASSWORD"), host="localhost", port="5432"
            )
    cur = conn.cursor()
        
    cur.execute(            
        "UPDATE products SET name = %s, price = %s WHERE id = %s;",
        (product.name, product.price, product_id)
    )
    conn.commit()
    cur.close()
    conn.close()

    return {"status": "success", "message": "Товар обновлен"}


@app.delete("/delete_product/{product_id}")
def delete_product(product_id: int):
    conn = psycopg2.connect(
                dbname=os.getenv("DB_NAME"), user=os.getenv("DB_USER"), password=os.getenv("DB_PASSWORD"), host="localhost", port="5432"
            )
    cur = conn.cursor()
        
    cur.execute(            
        "DELETE FROM products WHERE id = %s;",
        (product_id,)
    )
    conn.commit()
    cur.close()
    conn.close()

    return {"status": "success", "message": "Товар обновлен"}