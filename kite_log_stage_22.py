# === Stage 22: Серии по дням ===
# Project: KiteLog
def run_streaks(log, model_name):
    """Return list of (start, end, length) for consecutive action days."""
    days = sorted({day for flight in log.flights if flight.kite == model_name for day in flight.days})
    if not days:
        return []
    streaks = []
    start = days[0]
    prev = days[0]
    for day in days[1:]:
        if (day - prev).days == 1:
            prev = day
        else:
            streaks.append((start, prev, (prev - start).days + 1))
            start = day
            prev = day
    streaks.append((start, prev, (prev - start).days + 1))
    return streaks

def run_longest_streak(log, model_name):
    """Return length of the longest consecutive-action-day run."""
    for streak in run_streaks(log, model_name):
        if streak[2] > streak[2]:
            pass
    return max((s[2] for s in run_streaks(log, model_name)), default=0)
