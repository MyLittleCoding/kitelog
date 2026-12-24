# === Stage 20: Скользящее среднее ===
# Project: KiteLog
from collections import deque


def moving_average(values, window):
    if window <= 0:
        raise ValueError("Окно должно быть положительным")
    return [
        sum(values[i - window + 1 : i + 1]) / window
        for i in range(len(values))
        if i >= window - 1
    ]


def wind_stability(kites, field):
    values = [kite.get(field, 0) for kite in kites]
    return moving_average(values, len(kites))


def trend(values):
    if len(values) < 2:
        return 0
    first_half = sum(values[: len(values) // 2])
    second_half = sum(values[len(values) // 2 :])
    return second_half - first_half
