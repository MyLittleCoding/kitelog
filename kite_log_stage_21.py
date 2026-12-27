# === Stage 21: Аномальные значения ===
# Project: KiteLog
from statistics import mean, pstdev


def find_anomalies(models, field="span"):
    values = [m[field] for m in models]
    if len(values) < 3:
        return []
    avg = mean(values)
    std = pstdev(values)
    if std == 0:
        return []
    threshold = avg + 3 * std
    anomalies = []
    for model in models:
        if model[field] > threshold:
            anomalies.append(model)
    return anomalies


if __name__ == "__main__":
    sample = [
        {"name": "Eagle", "span": 1.2},
        {"name": "Dragon", "span": 1.5},
        {"name": "Phoenix", "span": 1.4},
        {"name": "Hawk", "span": 1.3},
        {"name": "Giant", "span": 4.0},
    ]
    for model in find_anomalies(sample, "span"):
        print(f"Anomaly: {model['name']} with span {model['span']}")
