# === Stage 17: Просмотр истории ===
# Project: KiteLog
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass(frozen=True)
class Kite:
    name: str
    type: str
    span: float
    wind: str

    def compact(self) -> str:
        return f"{self.name} [{self.type}] {self.span} {self.wind}"


@dataclass(frozen=True)
class Flight:
    date: str
    wind: str
    duration: int
    notes: str = ""

    def compact(self) -> str:
        base = f"{self.date} {self.wind} {self.duration} мин"
        return f"{base} {self.notes}" if self.notes else base


@dataclass(frozen=True)
class Repair:
    date: str
    problem: str
    fix: str

    def compact(self) -> str:
        return f"{self.date} {self.problem} -> {self.fix}"


@dataclass(frozen=True)
class KiteRecord:
    kite: Kite
    flights: List[Flight] = field(default_factory=list)
    repairs: List[Repair] = field(default_factory=list)

    def view(self) -> str:
        lines = [self.kite.compact()]
        if self.flights:
            lines.append(f"  Полёты ({len(self.flights)}):")
            lines.extend(self.flights.compact() for flight in self.flights)
        if self.repairs:
            lines.append(f"  Ремонт ({len(self.repairs)}):")
            lines.extend(self.repairs.compact() for repair in self.repairs)
        return "\n".join(lines)


def show_kite_history(record: KiteRecord) -> str:
    return record.view()


if __name__ == "__main__":
    sample = KiteRecord(
        kite=Kite("Орёл", "ромбик", 1.2, "3-5 м/с"),
        flights=[
            Flight("2024-05-01", "4 м/с", 45, "спокойно"),
            Flight("2024-05-10", "6 м/с", 20, "сильный порыв"),
        ],
        repairs=[Repair("2024-05-12", "порвано крыло", "замена плёнки")],
    )
    print(show_kite_history(sample))
