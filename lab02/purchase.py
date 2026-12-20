price = int(input("Цена: "))
count = int(input("Количество: "))
paid = int(input("Внесено: "))
cost = price * count
print("Стоимость:", cost)
print("Сдача:", paid - cost)
