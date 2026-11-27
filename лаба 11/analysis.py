def validate_todos(data):
    if not isinstance(data, list):
        raise ValueError("Корень JSON должен быть списком")

    ids = set()
    for i in range(len(data)):
        item = data[i]
        if not isinstance(item, dict):
            raise ValueError(f"Запись {i}: должен быть словарь")

        for key in ["id", "userId", "title", "completed"]:
            if key not in item:
                raise ValueError(f"Запись {i}: нет ключа '{key}'")

        task_id = item["id"]
        if type(task_id) is not int or task_id <= 0:
            raise ValueError(f"Запись {i}: id должен быть положительным целым")
        if task_id in ids:
            raise ValueError(f"Запись {i}: повторяющийся id {task_id}")
        ids.add(task_id)

        user_id = item["userId"]
        if type(user_id) is not int or user_id <= 0:
            raise ValueError(f"Запись {i}: userId должен быть положительным целым")

        title = item["title"]
        if not isinstance(title, str) or title.strip() == "":
            raise ValueError(f"Запись {i}: title должен быть непустой строкой")

        if type(item["completed"]) is not bool:
            raise ValueError(f"Запись {i}: completed должен быть bool")


def completion_counts(todos):
    counts = {}
    for task in todos:
        uid = task["userId"]
        if uid not in counts:
            counts[uid] = 0
        if task["completed"]:
            counts[uid] += 1
    return counts


def top_users(counts):
    if not counts:
        return []
    max_done = max(counts.values())
    if max_done == 0:
        return []
    leaders = []
    for uid, done in counts.items():
        if done == max_done:
            leaders.append(uid)
    return sorted(leaders)


def leader_completed_tasks(todos):
    counts = completion_counts(todos)
    leaders = set(top_users(counts))
    if not leaders:
        return []
    result = []
    for task in todos:
        if task["userId"] in leaders and task["completed"]:
            result.append(task)
    return result


def select_tasks(todos, user_id, parameter=None):
    if parameter is None or not isinstance(parameter, str) or parameter.strip() == "":
        raise ValueError("Нужна непустая подстрока для поиска")
    sub = parameter.strip().lower()
    result = []
    for task in todos:
        if task["userId"] == user_id and task["completed"]:
            if sub in task["title"].lower():
                result.append(task)
    return result
