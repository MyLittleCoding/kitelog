# === Stage 19: Недельный отчёт ===
# Project: KiteLog
def generate_weekly_report(kites, flights):
    """
    Генерация недельного отчёта по змеям и полётам в виде текстовой таблицы.

    Args:
        kites: список объектов с полями name, type, span, wind
        flights: список полётов, каждый полёт относится к змею по name

    Returns:
        строка с отчётом
    """
    from collections import defaultdict

    header = f"Недельный отчёт: {len(kites)} змеев, {len(flights)} полётов"
    lines = [header, "=" * len(header)]

    kites_by_name = {kite.name: kite for kite in kites}
    flights_by_kite = defaultdict(list)
    for flight in flights:
        flights_by_kite[flight.kite_name].append(flight)

    for kite in kites:
        kite_flights = flights_by_kite.get(kite.name, [])
        lines.append("")
        lines.append(f"Змей: {kite.name}")
        lines.append(f"  Тип: {kite.type}")
        lines.append(f"  Размах: {kite.span}")
        lines.append(f"  Ветер: {kite.wind}")
        lines.append(f"  Количество полётов: {len(kite_flights)}")

        if kite_flights:
            lines.append("  Полёты:")
            for flight in kite_flights:
                lines.append(
                    f"    - {flight.date} | "
                    f"условия: {flight.conditions} | "
                    f"результат: {flight.result}"
                )

    lines.append("")
    return "\n".join(lines)


def format_flight_table(flights):
    """Форматирование полётов в виде текстовой таблицы."""
    header = "Дата" + " " * 12 + "Условия" + " " * 8 + "Результат"
    lines = [header, "-" * len(header)]

    for flight in flights:
        line = f"{flight.date:<12}|{flight.conditions:<8}|{flight.result}"
        lines.append(line)

    return "\n".join(lines)
