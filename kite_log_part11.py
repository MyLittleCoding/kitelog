# === Stage 11: Быстрые фильтры ===
# Project: KiteLog
from datetime import datetime, timedelta


def _now():
    return datetime.now()


def is_today(flight, reference=None):
    if reference is None:
        reference = _now()
    return flight["date"] >= reference.date() - timedelta(days=1)


def is_this_week(flight, reference=None):
    if reference is None:
        reference = _now()
    start = reference.date() - timedelta(days=reference.weekday())
    return start <= flight["date"] <= reference.date()


def is_overdue(flight, reference=None):
    if reference is None:
        reference = _now()
    return flight["due_date"] is not None and flight["due_date"] < reference.date()


def filter_kites_by(flights, predicate):
    return [kite for kite in flights if predicate(kite)]


def filter_today(flights, reference=None):
    return filter_kites_by(flights, is_today)


def filter_this_week(flights, reference=None):
    return filter_kites_by(flights, is_this_week)


def filter_overdue(flights, reference=None):
    return filter_kites_by(flights, is_overdue)
