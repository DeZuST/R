def word_counts(text):
    counts = {}
    for word in text.lower().split():
        clean = word.strip(".,!?;:")
        if clean != "":
            counts[clean] = counts.get(clean, 0) + 1
    return counts


def print_word_counts(counts):
    for word in sorted(counts):
        print(f"{word}: {counts[word]}")


def common_topics(first, second):
    return sorted(set(first) & set(second))


def all_topics(first, second):
    return sorted(set(first) | set(second))


def demo_record_and_pair():
    record = {"title": "Основы Python", "hours": 6}
    record["hours"] = 8
    record["completed"] = False
    pair = (record["title"], record["hours"])
    title, hours = pair
    print("Запись:", record)
    print(f"Пара: {title}, {hours}")


def totals_by_category(records):
    totals = {}
    for record in records:
        cat = record["category"]
        totals[cat] = totals.get(cat, 0) + record["amount"]
    return totals


def titles_in_category(records, category):
    titles = []
    for record in records:
        if record["category"] == category:
            titles.append(record["title"])
    return titles


photo_records = [
    {"title": "Прогулка по набережной", "category": "пейзажи", "amount": 45},
    {"title": "Студийная съёмка Анны", "category": "портреты", "amount": 32},
    {"title": "Закат в горах", "category": "пейзажи", "amount": 60},
    {"title": "Концерт в филармонии", "category": "репортаж", "amount": 110},
    {"title": "Семейная фотосессия", "category": "портреты", "amount": 54},
    {"title": "Осенний парк", "category": "пейзажи", "amount": 38}
]


if __name__ == "__main__":
    print("Частоты слов:")
    print_word_counts(word_counts("Python, python! SQL; git, python."))

    print()
    print("Общие темы:", common_topics(["python", "sql", "python"], ["sql", "git"]))
    print("Все темы:", all_topics(["python", "sql", "python"], ["sql", "git"]))

    print()
    demo_record_and_pair()

    print()
    print("Сводка по категориям (снимки):")
    totals = totals_by_category(photo_records)
    for cat in sorted(totals):
        print(f"{cat}: {totals[cat]}")

    chosen = input("\nВведите категорию: ").strip()
    print("Результат поиска:", titles_in_category(photo_records, chosen))
