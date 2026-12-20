from pathlib import Path
from tempfile import TemporaryDirectory
from storage import load_records, save_records

with TemporaryDirectory() as directory:
    path = Path(directory) / "data.json"
    records = [{"id": 1, "title": "Турнир", "category": "спорт",
                "amount": 20, "completed": True}]
    save_records(path, records)
    assert load_records(path) == records
    save_records(path, [])
    assert load_records(path) == []
    path.write_text("{", encoding="utf-8")
    old = path.read_bytes()
    try:
        load_records(path)
    except ValueError:
        pass
    else:
        assert False
    assert path.read_bytes() == old
    save_records(path, records)
    old = path.read_bytes()
    try:
        save_records(path, [dict(records[0], amount=True)])
    except ValueError:
        pass
    else:
        assert False
    assert path.read_bytes() == old
print("Проверки хранения пройдены")
