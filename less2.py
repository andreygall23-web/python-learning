# Спрашиваем год рождения. 
# Поскольку input() возвращает текст, мы сразу оборачиваем его в int(), чтобы сделать числом.
#birth_year = int(input("В каком году вы родились? "))

#current_year = 2030

# Вычисляем возраст
#age = current_year - birth_year

# Выводим результат
#print("Ваш возраст:", age)

item_name = input("Товар: ")
price = float(input("Цена: "))
quantity = int (input("Количество: "))

total = price * quantity
discount = total * 0.10
final_price = total - discount

print(f"Итоговая стоимость товара {item_name} в количестве {quantity} составляет {final_price}")