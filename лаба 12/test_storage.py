import json
from pathlib import Path
from tempfile import TemporaryDirectory

from storage import load_records, save_records


with TemporaryDirectory() as directory:
    folder = Path(directory)
    data_path = folder / "data.json"

    try:
        load_records(data_path)
    except FileNotFoundError:
        pass
    else:
        assert False, "Ожидался FileNotFoundError"

    records = [
        {"id": 1, "title": "Закат", "category": "пейзажи", "amount": 35, "completed": True},
        {"id": 2, "title": "Студия", "category": "портреты", "amount": 50, "completed": False, "note": "RAW"},
    ]
    save_records(data_path, records)
    loaded = load_records(data_path)
    assert loaded == records

    broken_path = folder / "broken.json"
    broken_text = "{not valid json"
    broken_path.write_text(broken_text, encoding="utf-8")
    try:
        load_records(broken_path)
    except json.JSONDecodeError:
        pass
    else:
        assert False, "Ожидался JSONDecodeError"
    assert broken_path.read_text(encoding="utf-8") == broken_text

    dup_path = folder / "dup.json"
    dup_data = [
        {"id": 1, "title": "А", "category": "к", "amount": 1, "completed": False},
        {"id": 1, "title": "Б", "category": "к", "amount": 2, "completed": True},
    ]
    dup_text = json.dumps(dup_data, ensure_ascii=False, indent=2)
    dup_path.write_text(dup_text, encoding="utf-8")
    try:
        load_records(dup_path)
    except ValueError:
        pass
    else:
        assert False, "Ожидался ValueError для повторяющегося ID"
    assert dup_path.read_text(encoding="utf-8") == dup_text

print("Все проверки test_storage.py пройдены")
