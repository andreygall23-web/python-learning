#student = {
#    "name": "Андрей",
#    "age": 34,
#    "city": "Москва"
#}

#print(student["name"]) # Выведет: Андрей

#student["age"] = 35 # Изменили возраст
#student["email"] = "test@mail.ru" # Добавили новый ключ

user = {
    "name" : "Андрей",
    "age" : 34,
    "city" : "Москва"
}

print(user)

user["age"]=user["age"] +1
user["hobbi"] = "Программирование"

print(f"Пользователь: {user["name"]}, Возраст: {user["age"]}, Город: {user["city"]}, Хобби: {user["hobbi"]}")
for key in user:
    print(f"Ключ: {key}, Значение: {user[key]}")