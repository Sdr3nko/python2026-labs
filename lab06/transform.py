numbers = list(map(int, input("Числа: ").split()))
result = []
for number in numbers:
    result.append(abs(number))
print("Исходный:", numbers)
print("Новый:", result)
