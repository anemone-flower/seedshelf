from datetime import timedelta
import datetime


def last_n_days(records: list, days: int = 30) -> list:
    """Записать в список только те записи, которые относятся к последним `days` дням.

    Функция берёт список записей о посевах/рассаде и оставляет в нём только те,
    чей день посева (поле ``sown_date``) не старше переданного количества дней.
    Аргумент ``days`` задаёт горизонт в днях относительно текущего момента.

    Параметры
    ----------
    records : list
        Источниковый список записей. Должен быть списком объектов, в которых есть
        атрибут ``sown_date`` (тип ``datetime``).
    days : int, по умолчанию 30
        Количество дней, за которое нужно вернуться назад. Должно быть не
        отрицательным целым числом.

    Возвращает
    ----------
    list
        Фильтрованный список записей, отсортированный по дате посева в порядке
        возрастания (от самых ранних к самым поздним).

    Исключения
    ----------
    TypeError
        Если ``records`` не является списком или ``days`` не является целым
        числом.
    ValueError
        Если ``days`` меньше нуля.
    AttributeError
        Если в какой-либо записи отсутствует поле ``sown_date``.
    """
    if not isinstance(records, list):
        raise TypeError("records должен быть списком")
    if isinstance(days, bool) or not isinstance(days, int):
        raise TypeError("days должен быть целым числом")
    if days < 0:
        raise ValueError("days не может быть отрицательным")

    cutoff = datetime.now() - timedelta(days=days)

    filtered = []
    for record in records:
        if not hasattr(record, "sown_date"):
            raise AttributeError(f"Запись {record!r} не содержит поля sown_date")
        sown_date = record.sown_date
        if isinstance(sown_date, datetime) and sown_date >= cutoff:
            filtered.append(record)

    filtered.sort(key=lambda record: record.sown_date)
    return filtered


def _coerce_date(value: object, name: str) -> datetime:
    """Преобразовать переданный аргумент к ``datetime``.

    Принимаются ``datetime`` и ``date``, а также строки в формате ``YYYY-MM-DD``.
    Любое другое значение вызывает ``TypeError``.
    """
    if isinstance(value, datetime):
        return value
    if isinstance(value, datetime.date):
        return datetime(value.year, value.month, value.day)
    if isinstance(value, str):
        return datetime.strptime(value, "%Y-%m-%d")
    raise TypeError(f"{name} должен быть datetime, date или строкой 'YYYY-MM-DD'")

def filter_by_date(records: list, start, end) -> list:
    """Записать в список только те записи, чей день посева попадает в диапазон.

    Функция фильтрует список записей о посевах/рассаде и оставляет в нём только
    те, чей день посева (поле ``sown_date``) находится в полуоткрытом диапазоне
    ``[start, end)`` — то есть включает ``start``, но исключает ``end``.
    Границы ``start`` и ``end`` могут быть переданы в любом порядке: если
    ``start`` позже ``end``, они автоматически поменяются местами.

    Параметры
    ----------
    records : list
        Источниковый список записей. Должен быть списком объектов, в которых есть
        атрибут ``sown_date`` (тип ``datetime``).
    start : datetime, date или str
        Начало диапазона дат. Строки должны быть в формате ``YYYY-MM-DD``.
    end : datetime, date или str
        Конец диапазона дат. Строки должны быть в формате ``YYYY-MM-DD``.

    Возвращает
    ----------
    list
        Фильтрованный список записей, отсортированный по дате посева в порядке
        возрастания (от самых ранних к самым поздним).

    Исключения
    ----------
    TypeError
        Если ``records`` не является списком или ``start``/``end`` имеют неподдерживаемый
        тип.
    ValueError
        Если ``start`` позже ``end`` (после приведения к ``datetime``).
    AttributeError
        Если в какой-либо записи отсутствует поле ``sown_date``.
    """
    if not isinstance(records, list):
        raise TypeError("records должен быть списком")

    start = _coerce_date(start, "start")
    end = _coerce_date(end, "end")
    if start > end:
        raise ValueError("start не может быть позже end")

    lower = min(start, end)
    upper = max(start, end)

    filtered = []
    for record in records:
        if not hasattr(record, "sown_date"):
            raise AttributeError(f"Запись {record!r} не содержит поля sown_date")
        sown_date = record.sown_date
        if isinstance(sown_date, datetime) and lower <= sown_date < upper:
            filtered.append(record)

    filtered.sort(key=lambda record: record.sown_date)
    return filtered
