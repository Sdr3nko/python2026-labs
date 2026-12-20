def validate_records(records):
    """Проверить структуру; список не изменяется."""
    if not isinstance(records, list):
        raise ValueError("Корень JSON должен быть списком")
    ids = set()
    for index, record in enumerate(records, 1):
        if not isinstance(record, dict):
            raise ValueError(f"Запись {index}: требуется словарь")
        if type(record.get("id")) is not int or record["id"] <= 0:
            raise ValueError(f"Запись {index}: неверный ID")
        if record["id"] in ids:
            raise ValueError(f"Запись {index}: повторный ID")
        ids.add(record["id"])
        for key in ("title", "category"):
            if not isinstance(record.get(key), str) or not record[key].strip():
                raise ValueError(f"Запись {index}: неверное поле {key}")
        if type(record.get("amount")) is not int or record["amount"] < 0:
            raise ValueError(f"Запись {index}: неверное количество")
        if type(record.get("completed")) is not bool:
            raise ValueError(f"Запись {index}: неверный статус")

def add_record(records, title, category, amount):
    """Добавить корректную запись в список и вернуть её."""
    if not isinstance(title, str) or not isinstance(category, str):
        raise ValueError("Название и категория должны быть строками")
    record = {"id": max((row["id"] for row in records), default=0) + 1,
              "title": title.strip(), "category": category.strip(),
              "amount": amount, "completed": False}
    validate_records([record])
    records.append(record)
    return record

def find_records(records, query):
    """Найти по названию без учёта регистра, не меняя список."""
    query = query.strip().casefold()
    if not query:
        raise ValueError("Пустой запрос")
    return [record for record in records if query in record["title"].casefold()]

def set_completed(records, record_id, completed):
    """Изменить статус записи; False, если ID отсутствует."""
    if type(completed) is not bool:
        raise ValueError("Статус должен быть bool")
    for record in records:
        if record["id"] == record_id:
            record["completed"] = completed
            return True
    return False

def delete_record(records, record_id):
    """Удалить по ID; False, если ID отсутствует."""
    for index, record in enumerate(records):
        if record["id"] == record_id:
            del records[index]
            return True
    return False

def statistics(records):
    """Вернуть статистику; исходный список не меняется."""
    completed = sum(record["completed"] for record in records)
    totals = {}
    for record in records:
        category = record["category"].strip()
        totals[category] = totals.get(category, 0) + record["amount"]
    return {"count": len(records), "completed": completed,
            "pending": len(records) - completed,
            "amount": sum(record["amount"] for record in records),
            "categories": totals}
