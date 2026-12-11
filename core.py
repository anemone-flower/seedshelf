"""Модели и базовые данные SeedShelf."""

from __future__ import annotations

from typing import Any

RECORD_FIELDS = ("name", "variety", "sow_date", "quantity")


def demo_records() -> list[dict[str, Any]]:
    """Демонстрационные записи проекта."""
    return [
        {"name": "Пример 1", "variety": "Пример 1", "sow_date": "2026-12-21", "quantity": 1},
        {"name": "Пример 2", "variety": "Пример 2", "sow_date": "2026-12-22", "quantity": 2}
    ]
