# А: строки склеиваются; ожидается числовая сумма 5.
first = "2"
second = "3"
print("А, до:", type(first), type(second))
first = int(first)
second = int(second)
print("А, после:", type(first), type(second))
print("А, сумма:", first + second)
# Б: input возвращает str, сложение с int вызывает TypeError.
age = input("Возраст: ")
print("Б, до:", type(age))
age = int(age)
print("Б, после:", type(age))
print("Б, через год:", age + 1)
# В: сначала сложить все числа, затем поделить.
first = 4
second = 7
third = 10
print("В, среднее:", (first + second + third) / 3)
