import random
 

name = input("Привет! Как тебя зовут?\n")

print("Привет " + name)

print("Добро пожаловаь в игру 0D Darts! Сейчас я расскажу правила игры.")

print("Три раунда, 5 попыток макс. 50 баллов")

ready = input("Вы готовы дети?\n")

if ready == "да" or ready == "Да" or ready == "ДА":
    counter = 1
    result = 0
    while counter <= 3:
       print("Бросок номер", counter)
       points = random.randint(10, 50)
       print("Ты получил", points, "баллов\n")
       result += points
       counter += 1
       
    print("Итоговый результат:", result)
else:
    print("Ну тогда до следующей встречи!")