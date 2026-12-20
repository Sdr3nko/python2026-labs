numbers = list(map(int, input("Числа: ").split()))
selected = []
for number in numbers:
    if number % 5 == 0:
        selected.append(number)
print("Выборка:", selected)
print("Количество:", len(selected))
print("Сумма:", sum(selected))
print("Сортировка:", sorted(selected))
