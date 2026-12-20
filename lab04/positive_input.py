rejected = 0
number = int(input("Число: "))
while number <= 0:
    rejected += 1
    number = int(input("Число: "))
print("Квадрат:", number ** 2)
print("Отклонено:", rejected)
