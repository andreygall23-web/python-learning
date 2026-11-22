#def say_hello():
#    print("Привет!")
#    print("Добро пожаловать!")

# Вызов функции (без этого код внутри нее не выполнится)
#count = 0
#while count < 3:
#    say_hello()
#    count = count + 1

#def greet(name):
#    print(f"Привет, {name}!")

#greet("Андрей") # Выведет: Привет, Андрей!
#greet("Мария")  # Выведет: Привет, Мария!

#def add(a, b):
#    return a + b  # Возвращает сумму

#result = add(5, 3) # В result попадет 8
#print(result)

def add(a, b):
    return a+b
def subtract(a, b):
    return a-b
def multiply(a, b):
    return a*b
def divide(a, b):
    return a/b

num1 = int(input("Введите число а: "))
print(f"Вы ввели {num1}")
num2 = int(input("Введите число b: "))
print(f"Вы ввели {num2}")

res1=add(num1,num2)
res2=subtract(num1,num2)
res3=multiply(num1,num2)
res4=divide(num1,num2)

print(f"Результат сложения чисел {num1} и {num2} равен {add(num1, num2)}")
print(f"Результат вычитания чисел {num1} и {num2} равен {res2}")
print(f"Результат умножения чисел {num1} и {num2} равен {res3}")
print(f"Результат деления чисел {num1} и {num2} равен {res4}")