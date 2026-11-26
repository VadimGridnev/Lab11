def validate_todos(data):
    """Проверить структуру списка задач.

    Корень — список словарей. У каждой записи:
      - id: положительное целое (type is int), уникальное;
      - userId: положительное целое (type is int);
      - title: непустая строка;
      - completed: логическое значение (type is bool).
    Дополнительные ключи допустимы.

    При нарушении выбрасывает ValueError с пояснением.
    """
    if type(data) is not list:
        raise ValueError("Корень JSON должен быть списком задач")

    seen_ids = set()

    for index, item in enumerate(data):
        where = f"Запись #{index}"

        if type(item) is not dict:
            raise ValueError(f"{where}: элемент должен быть словарём")

        # id
        if "id" not in item:
            raise ValueError(f"{where}: отсутствует поле 'id'")
        task_id = item["id"]
        if type(task_id) is not int:
            raise ValueError(f"{where}: 'id' должен быть целым числом, получено {type(task_id).__name__}")
        if task_id <= 0:
            raise ValueError(f"{where}: 'id' должен быть положительным, получено {task_id}")
        if task_id in seen_ids:
            raise ValueError(f"{where}: повторяющийся 'id' = {task_id}")
        seen_ids.add(task_id)

        # userId
        if "userId" not in item:
            raise ValueError(f"{where}: отсутствует поле 'userId'")
        user_id = item["userId"]
        if type(user_id) is not int:
            raise ValueError(f"{where}: 'userId' должен быть целым числом, получено {type(user_id).__name__}")
        if user_id <= 0:
            raise ValueError(f"{where}: 'userId' должен быть положительным, получено {user_id}")

        # title
        if "title" not in item:
            raise ValueError(f"{where}: отсутствует поле 'title'")
        title = item["title"]
        if type(title) is not str:
            raise ValueError(f"{where}: 'title' должен быть строкой, получено {type(title).__name__}")
        if not title.strip():
            raise ValueError(f"{where}: 'title' не должен быть пустым")

        # completed
        if "completed" not in item:
            raise ValueError(f"{where}: отсутствует поле 'completed'")
        completed = item["completed"]
        if type(completed) is not bool:
            raise ValueError(f"{where}: 'completed' должен быть bool, получено {type(completed).__name__}")

    return True


def completion_counts(todos):
    """Словарь {userId: количество выполненных задач} для всех пользователей набора."""
    counts = {}
    for item in todos:
        user_id = item["userId"]
        counts.setdefault(user_id, 0)
        if item["completed"]:
            counts[user_id] += 1
    return counts


def top_users(counts):
    """Отсортированный список userId с максимальным числом завершённых задач.

    Для пустого словаря или максимума 0 возвращает [].
    """
    if not counts:
        return []
    best = max(counts.values())
    if best == 0:
        return []
    return sorted(user_id for user_id, value in counts.items() if value == best)