from collections_lab import word_counts, common_topics, all_topics
from collections_lab import totals_by_category, titles_in_category, photo_records


assert word_counts("Python, python! SQL") == {"python": 2, "sql": 1}
assert word_counts("!!!") == {}
assert word_counts("") == {}

assert common_topics(["python", "sql", "python"], ["sql", "git"]) == ["sql"]
assert all_topics(["python", "sql", "python"], ["sql", "git"]) == ["git", "python", "sql"]
assert common_topics([], ["sql", "git", "sql"]) == []
assert all_topics([], ["sql", "git", "sql"]) == ["git", "sql"]
assert common_topics(["python"], []) == []
assert all_topics(["python", "python"], []) == ["python"]

records = [
    {"title": "A", "category": "основное", "amount": 4},
    {"title": "B", "category": "дополнительное", "amount": 2},
    {"title": "C", "category": "основное", "amount": 3}
]
saved = [record.copy() for record in records]

assert totals_by_category(records) == {"основное": 7, "дополнительное": 2}
assert titles_in_category(records, "основное") == ["A", "C"]
assert titles_in_category(records, "нет") == []
assert totals_by_category([]) == {}
assert records == saved

photo_saved = [record.copy() for record in photo_records]
assert totals_by_category(photo_records) == {"пейзажи": 143, "портреты": 86, "репортаж": 110}
assert titles_in_category(photo_records, "портреты") == ["Студийная съёмка Анны", "Семейная фотосессия"]
assert titles_in_category(photo_records, "макро") == []
assert photo_records == photo_saved

print("Тесты пройдены")
