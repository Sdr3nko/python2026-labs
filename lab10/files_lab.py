from pathlib import Path

def read_matrix(path):
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    if not lines:
        raise ValueError("Пустой файл")
    try:
        rows, columns = map(int, lines[0].split())
    except ValueError:
        raise ValueError("Строка 1: нужны два целых числа") from None
    if rows <= 0 or columns <= 0:
        raise ValueError("Строка 1: размеры должны быть положительными")
    if len(lines) != rows + 1:
        raise ValueError("Неверное количество строк данных")
    matrix = []
    for index, line in enumerate(lines[1:], 2):
        try:
            values = list(map(int, line.split()))
        except ValueError:
            raise ValueError(f"Строка {index}: нужна целая ячейка") from None
        if len(values) != columns:
            raise ValueError(f"Строка {index}: неправильное число столбцов")
        matrix.append(values)
    return matrix

def selected_sum(matrix):
    return sum(value for row in matrix for j, value in enumerate(row)
               if j % 2 == 1 and value > 0)
