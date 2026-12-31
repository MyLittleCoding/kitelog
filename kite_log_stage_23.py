# === Stage 23: Сравнение периодов ===
# Project: KiteLog
def summarize_period(flights):
    """Суммирует полёты за период по ключевым показателям."""
    if not flights:
        return {}
    total_flights = len(flights)
    successful = sum(1 for f in flights if f.get("success"))
    success_rate = successful / total_flights
    wind_speeds = [f.get("wind_speed", 0) for f in flights]
    avg_wind = sum(wind_speeds) / len(wind_speeds) if wind_speeds else 0
    return {
        "total": total_flights,
        "successful": successful,
        "success_rate": round(success_rate, 2),
        "avg_wind": round(avg_wind, 1),
    }

def compare_periods(period_a, period_b):
    """Сравнивает два периода по ключевым показателям."""
    summary_a = summarize_period(period_a)
    summary_b = summarize_period(period_b)
    if summary_a["total"] == 0:
        return {
            "period_a": {"total": 0, "success_rate": None, "avg_wind": None},
            "period_b": {"total": 0, "success_rate": None, "avg_wind": None},
            "winner": "period_b",
            "note": "Период A пуст.",
        }
    if summary_b["total"] == 0:
        return {
            "period_a": {"total": summary_a["total"], "success_rate": summary_a["success_rate"], "avg_wind": summary_a["avg_wind"]},
            "period_b": {"total": 0, "success_rate": None, "avg_wind": None},
            "winner": "period_a",
            "note": "Период B пуст.",
        }
    a_rate = summary_a["success_rate"]
    b_rate = summary_b["success_rate"]
    if a_rate > b_rate:
        winner = "period_a"
    elif b_rate > a_rate:
        winner = "period_b"
    else:
        winner = "tie"
    if summary_a["avg_wind"] < summary_b["avg_wind"]:
        wind_leader = "period_a"
    elif summary_b["avg_wind"] < summary_a["avg_wind"]:
        wind_leader = "period_b"
    else:
        wind_leader = "tie"
    return {
        "period_a": {"total": summary_a["total"], "success_rate": a_rate, "avg_wind": summary_a["avg_wind"]},
        "period_b": {"total": summary_b["total"], "success_rate": b_rate, "avg_wind": summary_b["avg_wind"]},
        "winner": winner,
        "wind_leader": wind_leader,
    }
