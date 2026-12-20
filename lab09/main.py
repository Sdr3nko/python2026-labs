from table import row_sums, column_sums, diagonal_pattern, transform

rows = int(input("Строк: "))
columns = int(input("Столбцов: "))
matrix = []
for i in range(rows):
    while True:
        row = list(map(int, input(f"Строка {i + 1}: ").split()))
        if len(row) == columns:
            matrix.append(row)
            break
        print("Неправильная длина строки")
print("Суммы строк:", row_sums(matrix))
print("Суммы столбцов:", column_sums(matrix))
size = int(input("Размер узора: "))
while size < 1:
    size = int(input("Введите положительный размер: "))
for row in diagonal_pattern(size):
    print(*row)
print("Исходная:", matrix)
print("Новая:", transform(matrix))
