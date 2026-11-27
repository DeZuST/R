import json
from pathlib import Path
from analysis import validate_todos, completion_counts, top_users
from analysis import leader_completed_tasks, select_tasks


def read_user_id():
    while True:
        raw = input("Введите user_id: ").strip()
        try:
            value = int(raw)
        except ValueError:
            print("Нужно ввести целое число")
            continue
        if value <= 0:
            print("user_id должен быть больше нуля")
            continue
        return value


def read_substring():
    while True:
        text = input("Введите подстроку для поиска в названии: ").strip()
        if text == "":
            print("Подстрока не может быть пустой")
            continue
        return text


def main():
    folder = Path(__file__).resolve().parent
    todos_path = folder / "todos.json"
    leaders_path = folder / "leaders.json"
    selected_path = folder / "selected.json"

    try:
        with open(todos_path, "r", encoding="utf-8") as file:
            todos = json.load(file)
        validate_todos(todos)
    except FileNotFoundError:
        print("Файл todos.json не найден")
        return
    except UnicodeError:
        print("Ошибка кодировки todos.json")
        return
    except json.JSONDecodeError as err:
        print(f"Некорректный JSON: {err}")
        return
    except ValueError as err:
        print(f"Ошибка структуры данных: {err}")
        return
    except OSError as err:
        print(f"Ошибка чтения файла: {err}")
        return

    counts = completion_counts(todos)
    leaders = top_users(counts)
    leaders_tasks = leader_completed_tasks(todos)

    print("Выполнено задач по пользователям:")
    for uid in sorted(counts):
        print(f"Пользователь {uid}: {counts[uid]}")
    print("Лидеры:", leaders)

    user_id = read_user_id()
    sub = read_substring()
    selected = select_tasks(todos, user_id, sub)
    print(f"Найдено задач по варианту: {len(selected)}")

    try:
        with open(leaders_path, "w", encoding="utf-8") as file:
            json.dump(leaders_tasks, file, ensure_ascii=False, indent=2)
        with open(selected_path, "w", encoding="utf-8") as file:
            json.dump(selected, file, ensure_ascii=False, indent=2)
    except OSError as err:
        print(f"Ошибка сохранения файлов: {err}")
        return

    print("Результаты сохранены в leaders.json и selected.json")


if __name__ == "__main__":
    main()
