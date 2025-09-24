a = input("Введіть речення: ")
count = sum(word.endswith('р') for word in a.split())
print("Кількість слів, які закінчуються на букву р:", count)