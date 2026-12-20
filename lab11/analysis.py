def validate_todos(data):
    if not isinstance(data, list):
        raise ValueError("Корень должен быть списком")
    ids = set()
    for i, record in enumerate(data, 1):
        if not isinstance(record, dict):
            raise ValueError(f"Запись {i}: нужен словарь")
        for key in ("id", "userId"):
            if type(record.get(key)) is not int or record[key] <= 0:
                raise ValueError(f"Запись {i}: неверное поле {key}")
        if record["id"] in ids:
            raise ValueError(f"Запись {i}: повторный id")
        ids.add(record["id"])
        if not isinstance(record.get("title"), str) or not record["title"].strip():
            raise ValueError(f"Запись {i}: пустое название")
        if type(record.get("completed")) is not bool:
            raise ValueError(f"Запись {i}: completed должен быть bool")

def completion_counts(todos):
    counts = {}
    for todo in todos:
        user = todo["userId"]
        counts[user] = counts.get(user, 0) + int(todo["completed"])
    return counts

def top_users(counts):
    if not counts or max(counts.values()) == 0:
        return []
    maximum = max(counts.values())
    return sorted(user for user, count in counts.items() if count == maximum)

def leader_tasks(todos):
    leaders = top_users(completion_counts(todos))
    return [task for task in todos if task["completed"] and task["userId"] in leaders]

def select_tasks(todos, user_id, parameter=None):
    if type(parameter) is not int or parameter < 0:
        raise ValueError("Порог должен быть неотрицательным целым")
    return [task for task in todos if task["userId"] == user_id
            and not task["completed"] and len(task["title"]) >= parameter]
