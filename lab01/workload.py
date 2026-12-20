first = input("Первый предмет: ")
second = input("Второй предмет: ")
first_count = int(input("Занятий по первому: "))
first_duration = int(input("Минут на первое занятие: "))
second_count = int(input("Занятий по второму: "))
second_duration = int(input("Минут на второе занятие: "))
available = float(input("Доступно часов в неделю: "))
first_minutes = first_count * first_duration
second_minutes = second_count * second_duration
total = first_minutes + second_minutes
hours = total / 60
print(f"{first}: {first_minutes} мин")
print(f"{second}: {second_minutes} мин")
print(f"Всего: {total} мин, {hours:.2f} ч")
print(f"Остаток: {available - hours:.2f} ч")
print(f"За четыре недели: {hours * 4:.2f} ч")
