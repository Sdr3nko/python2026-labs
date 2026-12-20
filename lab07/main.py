from functions import sum_digits, average, normalize_text, select_numbers

number = int(input("Целое число: "))
numbers = list(map(int, input("Список чисел: ").split()))
text = input("Текст: ")
threshold = int(input("Порог: "))
print("Сумма цифр:", sum_digits(number))
mean = average(numbers)
if mean is None:
    print("Нет данных")
else:
    print("Среднее:", mean)
print("Текст:", normalize_text(text))
print("Выборка:", select_numbers(numbers, threshold))
