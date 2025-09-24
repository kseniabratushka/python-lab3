a = input("Введіть речення: ")

words = a.split()

count = 0
for word in words:
    if word[-1:] == "р":
        count += 1

print("Кількість слів, які закінчуються на букву р:", count)