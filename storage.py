import json


def import_json(text: str) -> list:
    """Разбирает JSON-строку и возвращает список записей.

    Формат входного JSON — массив объектов, где каждый объект описывает
    запись каталога (например, ``{"name": ..., "amount": ..., "sown_on": ...}``).
    Небольшие проблемы в отдельных записях (отсутствующие или некорректные
    поля) пропускаются, чтобы один дефектный элемент не ломал весь импорт.

    Аргумент ``text`` должен быть строкой; пустая или только пробелы — допустимый
    вход, который возвращает пустой список.

    Возвращает список объектов ``dict`` с теми полями, которые удалось
    корректно распарсить. Если входной JSON некорректен, возвращается пустой
    список.
    """
    if not isinstance(text, str):
        raise TypeError(f"text должен быть str, а не {type(text).__name__}")

    stripped = text.strip()
    if not stripped:
        return []

    try:
        data = json.loads(stripped)
    except (json.JSONDecodeError, ValueError):
        return []

    if not isinstance(data, list):
        raise ValueError("JSON должен описывать массив записей")

    records: list = []
    for index, item in enumerate(data):
        if not isinstance(item, dict):
            continue

        name = item.get("name")
        if not isinstance(name, str) or not name.strip():
            continue

        amount = item.get("amount")
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            continue

        records.append({"name": name, "amount": amount})

    return records
