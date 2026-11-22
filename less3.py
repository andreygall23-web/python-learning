# Пример: проверка пароля
#password = input("Введите пароль: ")

#if password == "12345":
#    print("Доступ разрешен!")
#elif password == "admin":
#    print("Привет, админ!")
#else:
#    print("Неверный пароль!")


age = int(input("Сколько Вам лет? "))
if age < 7:
    print("Вам билет бесплатно!")
elif age >= 7 and age < 18:
    print("Детский билет: 300 руб.")
elif age >= 18 and age <= 60:
    print("Взрослый билет: 500 руб.")
elif age > 60:
    print("Пенсионный билет: 250 руб.")