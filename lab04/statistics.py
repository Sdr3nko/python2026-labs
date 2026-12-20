n = int(input("Количество: "))
number = int(input("Число: "))
total = number
positive = 0
if number > 0:
    positive += 1
maximum = number
for i in range(n - 1):
    number = int(input("Число: "))
    total += number
    if number > 0:
        positive += 1
    if number > maximum:
        maximum = number
print("Сумма:", total)
print("Положительных:", positive)
print("Максимум:", maximum)
