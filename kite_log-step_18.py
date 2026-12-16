# === Stage 18: Общая сводка ===
# Project: KiteLog
from collections import Counter


def summarize_kites(kites):
    """Формирует сводку по всем змеям: общее количество,
    распределение по типам и три самые свежие записи полётов."""

    total = len(kites)

    if total == 0:
        return {
            "total": 0,
            "by_type": {},
            "recent_flights": [],
        }

    by_type = dict(Counter(kite["type"] for kite in kites))

    flights = [flight for kite in kites for flight in kite.get("flights", [])]
    flights.sort(key=lambda f: f["date"], reverse=True)
    recent_flights = flights[:3]

    return {
        "total": total,
        "by_type": by_type,
        "recent_flights": recent_flights,
    }


if __name__ == "__main__":
    demo = [
        {"name": "Орлиный", "type": "классика", "span": 1.5, "wind": 3,
         "flights": [{"date": "2024-03-01", "duration": 12},
                     {"date": "2024-03-05", "duration": 8}]},
        {"name": "Бабочка", "type": "флажный", "span": 0.8, "wind": 5,
         "flights": [{"date": "2024-03-04", "duration": 20}]},
        {"name": "Орлиный", "type": "классика", "span": 1.2, "wind": 4,
         "flights": []},
    ]
    print(summarize_kites(demo))
