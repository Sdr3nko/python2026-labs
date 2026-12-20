import json
from pathlib import Path
from logic import validate_records

def load_records(path):
    """Прочитать и проверить JSON; ошибки передаются вызывающему коду."""
    records = json.loads(Path(path).read_text(encoding="utf-8"))
    validate_records(records)
    return records

def save_records(path, records):
    """Проверить список и сохранить его; при ошибке сообщить исключением."""
    validate_records(records)
    Path(path).write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n",
                          encoding="utf-8")
