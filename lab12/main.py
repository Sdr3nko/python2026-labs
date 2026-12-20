from pathlib import Path
from logic import add_record, find_records, set_completed, delete_record, statistics
from storage import load_records, save_records

def read_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Поле не может быть пустым")

def read_number(prompt, minimum):
    while True:
        try:
            value = int(input(prompt))
            if value >= minimum:
                return value
        except ValueError:
            pass
        print(f"Введите целое число не меньше {minimum}")

def show_records(records, empty="Нет записей"):
    if not records:
        print(empty)
    for record in sorted(records, key=lambda row: row["id"]):
        status = "проведено" if record["completed"] else "не проведено"
        print(f'{record["id"]}: {record["title"]} | {record["category"]} | '
              f'{record["amount"]} участников | {status}')

def save(path, records):
    try:
        save_records(path, records)
    except (OSError, ValueError) as error:
        print("Ошибка сохранения:", error)
        return False
    print("Данные сохранены")
    return True

def menu(records, path):
    while True:
        print("1. Показать  2. Добавить  3. Найти  4. Статус")
        print("5. Удалить   6. Статистика  7. Сохранить  8. Выйти")
        action = input("Команда: ").strip()
        if action == "1":
            show_records(records)
        elif action == "2":
            title = read_text("Название: ")
            category = read_text("Категория: ")
            amount = read_number("Участников: ", 0)
            record = add_record(records, title, category, amount)
            print("Добавлено, ID:", record["id"])
        elif action == "3":
            query = read_text("Поиск по названию: ")
            show_records(find_records(records, query), "Ничего не найдено")
        elif action == "4":
            record_id = read_number("ID: ", 1)
            if not any(record["id"] == record_id for record in records):
                print("ID не найден")
                continue
            status = input("1 — проведено, 0 — не проведено: ").strip()
            while status not in ("0", "1"):
                status = input("Введите 1 или 0: ").strip()
            set_completed(records, record_id, status == "1")
            print("Статус изменён")
        elif action == "5":
            record_id = read_number("ID: ", 1)
            if not any(record["id"] == record_id for record in records):
                print("ID не найден")
            elif input("Удалить? (да/нет): ").strip().lower() == "да":
                delete_record(records, record_id)
                print("Удалено")
            else:
                print("Отменено")
        elif action == "6":
            stats = statistics(records)
            print("Всего:", stats["count"])
            print("Проведено:", stats["completed"])
            print("Не проведено:", stats["pending"])
            print("Участников:", stats["amount"])
            for category in sorted(stats["categories"]):
                print(category, stats["categories"][category])
        elif action == "7":
            save(path, records)
        elif action == "8":
            answer = input("Сохранить? (да/нет): ").strip().lower()
            while answer not in ("да", "нет"):
                answer = input("Введите да или нет: ").strip().lower()
            if answer == "нет" or save(path, records):
                return
        else:
            print("Неизвестная команда")

def main(path=None):
    if path is None:
        path = Path(__file__).resolve().parent / "data.json"
    try:
        records = load_records(path)
    except FileNotFoundError:
        print("Файл отсутствует, создан пустой список")
        records = []
    except (OSError, ValueError) as error:
        print("Ошибка загрузки:", error)
        return
    menu(records, path)

if __name__ == "__main__":
    main()
