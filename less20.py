import psycopg2

conn = psycopg2.connect(
    dbname="shop",
    user="postgres",
    password="111111@N",
    host="localhost",
    port="5432"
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