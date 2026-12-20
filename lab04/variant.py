n = int(input("Количество: "))
count = 0
total = 0
for i in range(n):
    number = int(input("Число: "))
    if number % 5 == 0:
        count += 1
        total += number
print("Количество:", count)
print("Сумма:", total)
