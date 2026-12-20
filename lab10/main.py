from pathlib import Path
from files_lab import read_matrix, selected_sum
from table import row_sums, column_sums

def read_positive_integer():
    while True:
        try:
            number = int(input("Положительное целое: "))
        except ValueError:
            print("Не целое число")
            continue
        if number <= 0:
            print("Должно быть больше нуля")
        else:
            return number

def write_report(input_path, output_path):
    matrix = read_matrix(input_path)
    rows = " ".join(map(str, row_sums(matrix)))
    columns = " ".join(map(str, column_sums(matrix)))
    result = f"Суммы строк: {rows}\nСуммы столбцов: {columns}\nРезультат варианта: {selected_sum(matrix)}\n"
    Path(output_path).write_text(result, encoding="utf-8")

def main():
    print("Получено:", read_positive_integer())
    folder = Path(__file__).resolve().parent
    try:
        write_report(folder / "matrix.txt", folder / "report.txt")
        print("Отчёт сохранён")
    except FileNotFoundError:
        print("Файл не найден")
    except UnicodeError:
        print("Неправильная кодировка")
    except ValueError as error:
        print("Ошибка формата:", error)
    except OSError as error:
        print("Ошибка доступа:", error)

if __name__ == "__main__":
    main()
