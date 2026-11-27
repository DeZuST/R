import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analysis import validate_todos, completion_counts, top_users
from analysis import leader_completed_tasks, select_tasks
from fetch_profile import load_sample_profile


todos = [
    {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
    {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
    {"id": 3, "userId": 10, "title": "Строки", "completed": True},
    {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
    {"id": 5, "userId": 5, "title": "Списки", "completed": True}
]
saved = [item.copy() for item in todos]

validate_todos(todos)
counts = completion_counts(todos)
assert counts == {5: 2, 10: 2}
assert top_users(counts) == [5, 10]
leaders_tasks = leader_completed_tasks(todos)
assert [t["id"] for t in leaders_tasks] == [1, 3, 4, 5]

assert completion_counts([]) == {}
assert top_users({}) == []
assert leader_completed_tasks([]) == []

only_false = [
    {"id": 1, "userId": 3, "title": "А", "completed": False},
    {"id": 2, "userId": 4, "title": "Б", "completed": False}
]
assert completion_counts(only_false) == {3: 0, 4: 0}
assert top_users(completion_counts(only_false)) == []
assert leader_completed_tasks(only_false) == []

one_leader = [
    {"id": 1, "userId": 2, "title": "А", "completed": True},
    {"id": 2, "userId": 2, "title": "Б", "completed": True},
    {"id": 3, "userId": 1, "title": "В", "completed": True}
]
assert top_users(completion_counts(one_leader)) == [2]

selected = select_tasks(todos, 5, "и")
assert [t["id"] for t in selected] == [5]
assert [t["id"] for t in select_tasks(todos, 5, "И")] == [5]
assert [t["id"] for t in select_tasks(todos, 5, "СПИС")] == [5]
assert select_tasks(todos, 999, "и") == []
assert select_tasks(todos, 5, "неттакого") == []
assert todos == saved

bad_list = [
    {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
    [
        {"id": 1, "userId": 5, "title": "А", "completed": True},
        {"id": 1, "userId": 6, "title": "Б", "completed": False}
    ],
    [{"id": 1, "title": "Нет userId", "completed": True}],
    [{"id": 1, "userId": 5, "title": "А", "completed": "false"}],
    [{"id": True, "userId": 5, "title": "А", "completed": True}]
]

for bad in bad_list:
    try:
        validate_todos(bad)
    except ValueError:
        pass
    else:
        assert False, "Ошибка не обнаружена"

with TemporaryDirectory() as directory:
    file_path = Path(directory) / "selected.json"
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(selected, file, ensure_ascii=False, indent=2)
    with open(file_path, "r", encoding="utf-8") as file:
        loaded = json.load(file)
    assert loaded == selected

sample_path = Path(__file__).resolve().parent / "profile_sample.json"
profile = load_sample_profile(sample_path)
assert profile["login"] == "demo"
assert profile["name"] is None

print("Тесты пройдены")
