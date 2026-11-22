cart = ["Ноутбук", "Мышь", "Клавиатура", "Наушники"]
for i in range(len(cart)):
    print(f"{i+1}. {cart[i]}")

done_number = int(input("Какой товар вы хотите удалить (введите номер от 1 до 4)? "))
if 1 <= done_number <= 4:
    user_choice = done_number - 1
    cart.pop(user_choice)
    print(f"Товар удален. Ваша новая корзина: {cart}")
else:
    print("Введен неверный номер")