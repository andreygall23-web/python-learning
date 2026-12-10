import psycopg2

conn = psycopg2.connect(
    dbname="shop",
    user="postgres",
    password="111111@N",
    host="localhost",
    port="5432"
)

# 2. Создаем курсор
cur = conn.cursor()

# 3. Выполняем запрос
cur.execute("SELECT name, price FROM products;")

# 4. Получаем результат (fetchall забирает все строки)
rows = cur.fetchall()
print(rows)