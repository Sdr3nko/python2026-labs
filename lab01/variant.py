order = input("Название заказа (магазин для животных): ")
customer = input("Имя заказчика: ")
first = input("Первая позиция (упаковки корма): ")
first_count = int(input("Количество: "))
first_price = float(input("Цена: "))
second = input("Вторая позиция (игрушки): ")
second_count = int(input("Количество: "))
second_price = float(input("Цена: "))
delivery = float(input("Доставка: "))
paid = float(input("Внесено: "))
first_cost = first_count * first_price
second_cost = second_count * second_price
goods = first_cost + second_cost
total = goods + delivery
print(f"Заказ: {order}")
print(f"Заказчик: {customer}")
print(f"{first} | {first_count} | {first_price:.2f} | {first_cost:.2f}")
print(f"{second} | {second_count} | {second_price:.2f} | {second_cost:.2f}")
print(f"Товары: {goods:.2f}")
print(f"Всего: {total:.2f}")
print(f"Количество: {first_count + second_count}")
print(f"Сдача: {paid - total:.2f}")
