import json
from pathlib import Path
from logic import get_record_id, add_record, find_records
from logic import set_completed, delete_record, statistics
from storage import load_records, save_records


def read_text(prompt):
    while True:
        value = input(prompt).strip()
        if value == "":
            print("Значение не должно быть пустым")
            continue
        return value


def read_amount():
    while True:
        raw = input("Количество снимков: ").strip()
        try:
            value = int(raw)
        except ValueError:
            print("Нужно ввести целое число")
            continue
        if value < 0:
            print("Количество не может быть меньше нуля")
            continue
        return value


def read_id(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Нужно ввести целое число")
            continue
        if value <= 0:
            print("ID должен быть больше нуля")
            continue
        return value


def print_record(rec):
    if rec["completed"]:
        status = "обработка завершена"
    else:
        status = "не завершена"
    print(f"ID {rec['id']} | {rec['title']} | {rec['category']} | {rec['amount']} снимков | {status}")


def show_records(records):
    if not records:
        print("Нет записей")
        return
    for rec in sorted(records, key=get_record_id):
        print_record(rec)


def add_item(records):
    title = read_text("Название съёмки: ")
    category = read_text("Категория: ")
    amount = read_amount()
    rec = add_record(records, title, category, amount)
    print(f"Запись добавлена, ID = {rec['id']}")


def search_items(records):
    query = input("Что искать в названии: ").strip()
    if query == "":
        print("Поисковый запрос не должен быть пустым")
        return
    found = find_records(records, query)
    if not found:
        print("Ничего не найдено")
        return
    for rec in found:
        print_record(rec)


def change_status(records):
    rec_id = read_id("Введите ID записи: ")
    while True:
        ans = input("Статус (1 - выполнено, 2 - не выполнено): ").strip()
        if ans == "1":
            completed = True
            break
        if ans == "2":
            completed = False
            break
        print("Введите 1 или 2")
    if set_completed(records, rec_id, completed):
        print("Статус изменён")
    else:
        print("Запись с таким ID не найдена")


def remove_item(records):
    rec_id = read_id("Введите ID для удаления: ")
    found = False
    for rec in records:
        if rec["id"] == rec_id:
            found = True
            break
    if not found:
        print("Запись с таким ID не найдена")
        return
    confirm = input("Подтвердите удаление (введите 'да'): ").strip().lower()
    if confirm == "да":
        delete_record(records, rec_id)
        print("Запись удалена")
    else:
        print("Удаление отменено")


def show_stats(records):
    stats = statistics(records)
    print(f"Всего записей: {stats['total']}")
    print(f"Выполнено: {stats['completed']}")
    print(f"Не выполнено: {stats['not_completed']}")
    print(f"Всего снимков: {stats['total_amount']}")
    if stats["by_category"]:
        print("По категориям:")
        for cat in sorted(stats["by_category"]):
            print(f"  {cat}: {stats['by_category'][cat]}")


def save_data(data_path, records):
    try:
        save_records(data_path, records)
    except OSError as err:
        print(f"Ошибка сохранения: {err}")
        return False
    print("Данные сохранены")
    return True


def ask_exit(data_path, records):
    while True:
        ans = input("Сохранить данные перед выходом? (да/нет): ").strip().lower()
        if ans == "да":
            if save_data(data_path, records):
                return True
            print("Сохранить не удалось, возврат в меню")
            return False
        if ans == "нет":
            return True
        print("Введите 'да' или 'нет'")


def main():
    data_path = Path(__file__).resolve().parent / "data.json"
    try:
        records = load_records(data_path)
        print(f"Загружено записей: {len(records)}")
    except FileNotFoundError:
        records = []
        print("Файл data.json не найден, начат пустой список")
    except UnicodeError:
        print("Ошибка кодировки файла data.json")
        return
    except json.JSONDecodeError as err:
        print(f"Файл data.json повреждён: {err}")
        return
    except ValueError as err:
        print(f"Ошибка данных в data.json: {err}")
        return
    except OSError as err:
        print(f"Ошибка доступа к data.json: {err}")
        return

    while True:
        print("\nМеню:")
        print("1. Показать записи")
        print("2. Добавить запись")
        print("3. Найти записи")
        print("4. Изменить статус")
        print("5. Удалить запись")
        print("6. Показать статистику")
        print("7. Сохранить данные")
        print("8. Выйти")

        cmd = input("Команда (1-8): ").strip()
        if cmd == "1":
            show_records(records)
        elif cmd == "2":
            add_item(records)
        elif cmd == "3":
            search_items(records)
        elif cmd == "4":
            change_status(records)
        elif cmd == "5":
            remove_item(records)
        elif cmd == "6":
            show_stats(records)
        elif cmd == "7":
            save_data(data_path, records)
        elif cmd == "8":
            if ask_exit(data_path, records):
                print("Выход")
                break
        else:
            print("Неизвестная команда, введите число от 1 до 8")


if __name__ == "__main__":
    main()
