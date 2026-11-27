def get_record_id(record):
    """Возвращает id записи для сортировки."""
    return record["id"]


def validate_records(records):
    """Проверяет список записей, не изменяет данные; при ошибке вызывает ValueError."""
    if not isinstance(records, list):
        raise ValueError("Данные должны быть списком")

    ids = set()
    for i in range(len(records)):
        rec = records[i]
        if not isinstance(rec, dict):
            raise ValueError(f"Запись {i}: ожидался словарь")

        for key in ["id", "title", "category", "amount", "completed"]:
            if key not in rec:
                raise ValueError(f"Запись {i}: отсутствует ключ '{key}'")

        rec_id = rec["id"]
        if type(rec_id) is not int or rec_id <= 0:
            raise ValueError(f"Запись {i}: id должен быть положительным целым")
        if rec_id in ids:
            raise ValueError(f"Запись {i}: повторяющийся id {rec_id}")
        ids.add(rec_id)

        if not isinstance(rec["title"], str) or rec["title"].strip() == "":
            raise ValueError(f"Запись {i}: пустое название")

        if not isinstance(rec["category"], str) or rec["category"].strip() == "":
            raise ValueError(f"Запись {i}: пустая категория")

        amount = rec["amount"]
        if type(amount) is not int or amount < 0:
            raise ValueError(f"Запись {i}: amount должен быть целым >= 0")

        if type(rec["completed"]) is not bool:
            raise ValueError(f"Запись {i}: completed должен быть bool")


def add_record(records, title, category, amount):
    """Изменяет список records: добавляет новую запись с новым ID и возвращает её."""
    if not isinstance(title, str) or title.strip() == "":
        raise ValueError("Название не должно быть пустым")
    if not isinstance(category, str) or category.strip() == "":
        raise ValueError("Категория не должна быть пустой")
    if type(amount) is not int or amount < 0:
        raise ValueError("Количество снимков должно быть целым >= 0")

    if not records:
        next_id = 1
    else:
        max_id = records[0]["id"]
        for rec in records:
            if rec["id"] > max_id:
                max_id = rec["id"]
        next_id = max_id + 1

    new_rec = {
        "id": next_id,
        "title": title.strip(),
        "category": category.strip(),
        "amount": amount,
        "completed": False
    }
    records.append(new_rec)
    return new_rec


def find_records(records, query):
    """Не изменяет список; возвращает записи по подстроке названия без учёта регистра."""
    if not isinstance(query, str) or query.strip() == "":
        raise ValueError("Поисковый запрос не должен быть пустым")
    sub = query.strip().lower()
    result = []
    for rec in records:
        if sub in rec["title"].lower():
            result.append(rec)
    return sorted(result, key=get_record_id)


def set_completed(records, record_id, completed):
    """Изменяет статус записи по ID; возвращает True при успехе и False, если ID не найден."""
    if type(completed) is not bool:
        raise ValueError("Статус должен быть bool")
    for rec in records:
        if rec["id"] == record_id:
            rec["completed"] = completed
            return True
    return False


def delete_record(records, record_id):
    """Удаляет запись по ID без перенумерации; возвращает True или False."""
    for i in range(len(records)):
        if records[i]["id"] == record_id:
            del records[i]
            return True
    return False


def statistics(records):
    """Не изменяет список; возвращает общую статистику и суммы снимков по категориям."""
    total = len(records)
    done = 0
    total_amount = 0
    by_category = {}

    for rec in records:
        if rec["completed"]:
            done += 1
        total_amount += rec["amount"]
        cat = rec["category"].strip()
        by_category[cat] = by_category.get(cat, 0) + rec["amount"]

    return {
        "total": total,
        "completed": done,
        "not_completed": total - done,
        "total_amount": total_amount,
        "by_category": by_category
    }
