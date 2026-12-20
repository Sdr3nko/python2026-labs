numbers = list(map(int, input("Числа: ").split()))
if not numbers:
    print("Нет данных")
else:
    maximum = max(numbers)
    result = []
    for index, number in enumerate(numbers):
        if number == maximum:
            result.append(index)
    print(result)
