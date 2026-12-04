# === Stage 13: Массовое обновление ===
# Project: KiteLog
import copy
from typing import Callable, Iterable

__all__ = ("KiteLogUpdater",)


class KiteLogUpdater:
    """Массовое обновление выбранных змеев с предварительным просмотром."""

    def __init__(self, kites: Iterable[object]) -> None:
        self._kites = list(kites)

    def _select(self, predicate: Callable[[object], bool]) -> list[object]:
        return [kite for kite in self._kites if predicate(kite)]

    def preview(self, predicate: Callable[[object], bool],
                mutator: Callable[[object], None]) -> list[dict]:
        """Посчитать, что изменится: для каждого выбранного змея построить
        копию до и после применения mutator и вернуть список изменений."""
        changes = []
        for kite in self._select(predicate):
            before = copy.deepcopy(kite)
            mutator(kite)
            after = copy.deepcopy(kite)
            changes.append(self._diff(before, after))
        return changes

    @staticmethod
    def _diff(before: object, after: object) -> dict:
        result = {}
        before_attrs = vars(before)
        after_attrs = vars(after)
        for key, value in after_attrs.items():
            if key not in before_attrs or before_attrs[key] != value:
                result[key] = {"old": before_attrs.get(key), "new": value}
        return result

    def apply(self, predicate: Callable[[object], bool],
              mutator: Callable[[object], None]) -> int:
        """Применить mutator к всем змеям, подходящим под predicate.
        Возвращает количество изменённых записей."""
        count = 0
        for kite in self._select(predicate):
            mutator(kite)
            count += 1
        return count

    def apply_previewed(self, predicate: Callable[[object], bool],
                        mutator: Callable[[object], None]) -> int:
        """Предварительно показать изменения и только после этого применить."""
        self.preview(predicate, mutator)
        return self.apply(predicate, mutator)
