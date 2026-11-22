#count = 0
#while count < 3:
#    print("Шаг", count)
#    count = count + 1 # Меняем переменную, чтобы цикл не был бесконечным

#is_playing = True  # Свет горит, игра идет
#while is_playing:  # Пока свет горит...
#    answer = input("Хотите продолжить? (да/нет): ")
#    if answer == "нет":
#        is_playing = False # Щелкаем выключателем, свет гаснет, цикл останавливается

#import random
#secret = random.randint(1, 10)
#print("Загаданное число:", secret)

#import random
#secret_number = random.randint(1,10)
#is_guessed = False
#while not is_guessed:
#    guess = int(input("Угадайте число от 1 до 10: "))
#    if guess == secret_number:
#        print("Поздравляю! Вы угадали!")
#        is_guessed = True
#    elif guess < secret_number:
#        print("Загаданное число больше!")
#    elif guess > secret_number:
#        print("Загаданное число меньше!")

balance = 1000
is_working = True
while is_working:
    print(f"Ваш баланс: {balance}")
    amount = int(input("Сколько снять? (0 - выйти)"))
    if amount == 0:
        print("До свидания!")
        is_working = False
    elif amount > balance:
        print("Недостаточно средств!")
    elif 0 < amount <= balance:
        balance = balance - amount
        print(f"Купюры выданы. Остаток: {balance}")
    else:
        print("Ошибка! попробуйте снова")