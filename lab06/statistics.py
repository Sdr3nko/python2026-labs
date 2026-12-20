numbers = list(map(int, input("Числа: ").split()))
if not numbers:
    print("Нет данных")
else:
    print("Количество:", len(numbers))
    print("Сумма:", sum(numbers))
    print("Минимум:", min(numbers))
    print("Максимум:", max(numbers))
    print(f"Среднее: {sum(numbers) / len(numbers):.2f}")
