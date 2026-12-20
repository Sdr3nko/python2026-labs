from logic import validate_records, add_record, find_records, set_completed, delete_record, statistics

records = []
assert statistics(records) == {"count": 0, "completed": 0, "pending": 0,
                               "amount": 0, "categories": {}}
assert add_record(records, "  Python ", " учёба ", 4)["id"] == 1
assert add_record(records, "Python", "спорт", 2)["id"] == 2
assert records[0]["title"] == "Python"
assert len(find_records(records, "PY")) == 2
assert set_completed(records, 2, True)
assert not set_completed(records, 99, True)
assert not delete_record(records, 99)
assert statistics(records) == {"count": 2, "completed": 1, "pending": 1,
                               "amount": 6, "categories": {"учёба": 4, "спорт": 2}}
validate_records(records)
for bad in [{"id": True}, {"amount": True}, {"amount": -1},
            {"completed": 1}, {"title": ""}, {"category": " "}]:
    try:
        validate_records([dict(records[0], **bad)])
    except ValueError:
        pass
    else:
        assert False
try:
    validate_records([records[0], records[0]])
except ValueError:
    pass
else:
    assert False
assert delete_record(records, 1)
assert records[0]["id"] == 2
assert add_record(records, "Лекция", "учёба", 1)["id"] == 3
print("Проверки логики пройдены")
