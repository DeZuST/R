from logic import validate_records, add_record, find_records
from logic import set_completed, delete_record, statistics


assert statistics([]) == {
    "total": 0,
    "completed": 0,
    "not_completed": 0,
    "total_amount": 0,
    "by_category": {}
}
assert find_records([], "фото") == []

records = []
r1 = add_record(records, "  Свадьба  ", "  репортаж  ", 40)
r2 = add_record(records, "Свадьба", "портреты", 20)
assert r1["id"] == 1
assert r1["title"] == "Свадьба"
assert r1["category"] == "репортаж"
assert r1["completed"] is False
assert r2["id"] == 2

assert set_completed(records, 2, True) is True
assert set_completed(records, 99, True) is False

saved = [item.copy() for item in records]
assert statistics(records) == {
    "total": 2,
    "completed": 1,
    "not_completed": 1,
    "total_amount": 60,
    "by_category": {"репортаж": 40, "портреты": 20}
}
assert records == saved

found = find_records(records, "СВАДЬ")
assert [item["id"] for item in found] == [1, 2]
assert find_records(records, "пейзаж") == []
assert records == saved

assert delete_record(records, 99) is False
assert delete_record(records, 1) is True
assert [item["id"] for item in records] == [2]
r3 = add_record(records, "Закат", "пейзажи", 15)
assert r3["id"] == 3

bad_cases = [
    {"id": 1},
    [{"id": 1, "title": "А", "category": "б", "amount": 1, "completed": False},
     {"id": 1, "title": "В", "category": "б", "amount": 2, "completed": True}],
    [{"id": True, "title": "А", "category": "б", "amount": 1, "completed": False}],
    [{"id": 1, "title": "А", "category": "б", "amount": True, "completed": False}],
    [{"id": 1, "title": "А", "category": "б", "amount": -1, "completed": False}],
    [{"id": 1, "title": "   ", "category": "б", "amount": 1, "completed": False}],
    [{"id": 1, "title": "А", "category": "", "amount": 1, "completed": False}],
    [{"id": 1, "title": "А", "category": "б", "amount": 1, "completed": "false"}]
]

for bad in bad_cases:
    try:
        validate_records(bad)
    except ValueError:
        pass
    else:
        assert False, "Ошибка не обнаружена"

try:
    find_records(records, "   ")
except ValueError:
    pass
else:
    assert False, "Пустой запрос должен вызывать ошибку"

print("Тесты logic пройдены")
