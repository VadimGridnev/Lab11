import json
import sys

from analysis import validate_todos, completion_counts, top_users

INPUT_PATH = "todos.json"
LEADERS_PATH = "leaders.json"


def load_todos(path):
    """Прочитать и провалидировать todos.json. Возвращает список задач."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        raise SystemExit(f"Ошибка: файл '{path}' не найден")
    except UnicodeDecodeError as exc:
        raise SystemExit(f"Ошибка кодировки в '{path}': {exc}")
    except json.JSONDecodeError as exc:
        # Отдельный обработчик строго раньше общего ValueError
        raise SystemExit(f"Ошибка JSON в '{path}': {exc}")
    except OSError as exc:
        raise SystemExit(f"Ошибка доступа к '{path}': {exc}")

    try:
        validate_todos(data)
    except ValueError as exc:
        raise SystemExit(f"Ошибка структуры данных: {exc}")

    return data


def save_leaders(path, todos, leaders):
    """Сохранить завершённые задачи лидеров (в исходном порядке)."""
    leaders_set = set(leaders)
    payload = [
        item for item in todos
        if item["userId"] in leaders_set and item["completed"]
    ]
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)
            f.write("\n")
    except OSError as exc:
        raise SystemExit(f"Ошибка записи '{path}': {exc}")


def main():
    todos = load_todos(INPUT_PATH)

    counts = completion_counts(todos)
    leaders = top_users(counts)

    print("Сводка по завершённым задачам:")
    for user_id in sorted(counts):
        print(f"  userId {user_id}: {counts[user_id]}")

    if leaders:
        print("Лидеры (userId): " + ", ".join(str(u) for u in leaders))
    else:
        print("Лидеры: нет (нет завершённых задач)")

    save_leaders(LEADERS_PATH, todos, leaders)
    print(f"Результаты сохранены в '{LEADERS_PATH}'")


if __name__ == "__main__":
    main()