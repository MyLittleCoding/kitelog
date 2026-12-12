# === Stage 16: Смена статуса ===
# Project: KiteLog
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class KiteStatus(str, Enum):
    FLYING = "flying"
    STORED = "stored"
    REPAIR = "repair"
    BROKEN = "broken"

    TRANSITIONS = {
        KiteStatus.FLYING: {KiteStatus.STORED, KiteStatus.REPAIR, KiteStatus.BROKEN},
        KiteStatus.STORED: {KiteStatus.FLYING, KiteStatus.REPAIR, KiteStatus.BROKEN},
        KiteStatus.REPAIR: {KiteStatus.FLYING, KiteStatus.BROKEN},
        KiteStatus.BROKEN: {KiteStatus.STORED},
    }


@dataclass
class Kite:
    name: str
    model: str
    span: float
    wind: int
    status: KiteStatus = KiteStatus.STORED
    repair_reason: Optional[str] = field(default=None)


def set_kite_status(kite: Kite, new_status: KiteStatus, reason: str) -> None:
    if new_status not in KiteStatus.TRANSITIONS[kite.status]:
        raise ValueError(
            f"Недопустимый переход статуса: {kite.status.value} -> {new_status.value}"
        )
    kite.status = new_status
    if reason:
        kite.repair_reason = reason
    else:
        kite.repair_reason = None


if __name__ == "__main__":
    my_kite = Kite(name="Парус", model="Delta", span=2.4, wind=4)
    print(f"До: {my_kite.status.value}")
    set_kite_status(my_kite, KiteStatus.FLYING, "Хороший ветер")
    print(f"После: {my_kite.status.value} | Причина: {my_kite.repair_reason}")
    set_kite_status(my_kite, KiteStatus.BROKEN, "Порван хвост")
    print(f"После: {my_kite.status.value} | Причина: {my_kite.repair_reason}")
    try:
        set_kite_status(my_kite, KiteStatus.FLYING, "Невозможно")
    except ValueError as err:
        print(f"Ошибка: {err}")
