import json
from pathlib import Path
from analysis import validate_todos, completion_counts, top_users, leader_tasks, select_tasks

def read_integer(prompt, minimum):
    while True:
        try:
            number = int(input(prompt))
            if number >= minimum:
                return number
        except ValueError:
            pass
        print(f"Введите целое число не меньше {minimum}")

def run(folder):
    data = json.loads((folder / "todos.json").read_text(encoding="utf-8"))
    validate_todos(data)
    print("Количество выполненных:", completion_counts(data))
    print("Лидеры:", top_users(completion_counts(data)))
    user = read_integer("ID пользователя: ", 1)
    threshold = read_integer("Минимальная длина названия: ", 0)
    leaders = leader_tasks(data)
    selected = select_tasks(data, user, threshold)
    print("Выбранные ID:", [task["id"] for task in selected])
    for name, result in [("leaders.json", leaders), ("selected.json", selected)]:
        (folder / name).write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n",
                                   encoding="utf-8")
    print("Результаты сохранены")

def main():
    try:
        run(Path(__file__).resolve().parent)
    except FileNotFoundError:
        print("Файл не найден")
    except UnicodeError:
        print("Неправильная кодировка")
    except json.JSONDecodeError as error:
        print("Неверный JSON:", error)
    except ValueError as error:
        print("Ошибка структуры:", error)
    except OSError as error:
        print("Ошибка доступа:", error)

if __name__ == "__main__":
    main()
