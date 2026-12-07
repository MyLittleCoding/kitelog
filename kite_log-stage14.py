# === Stage 14: Избранное ===
# Project: KiteLog
import datetime


class KiteFavoriteManager:
    """Управление избранными моделями воздушных змеев."""

    def __init__(self):
        self._favorites = set()

    def add_favorite(self, kite):
        """Добавить змея в избранное. Возвращает True, если добавлен."""
        key = self._kite_key(kite)
        if key in self._favorites:
            return False
        self._favorites.add(key)
        kite.favorite = True
        return True

    def remove_favorite(self, kite):
        """Снять змея из избранного. Возвращает True, если был избран."""
        key = self._kite_key(kite)
        if key not in self._favorites:
            return False
        self._favorites.discard(key)
        kite.favorite = False
        return True

    def is_favorite(self, kite):
        """Проверить, является ли змей избранным."""
        return self._kite_key(kite) in self._favorites

    def toggle_favorite(self, kite):
        """Переключить статус избранного. Возвращает True, если теперь избран."""
        if self.is_favorite(kite):
            self.remove_favorite(kite)
            return False
        return self.add_favorite(kite)

    def favorite_list(self):
        """Возвратить список избранных змеев."""
        return [kite for kite in self._kite_iter() if self.is_favorite(kite)]

    def favorite_count(self):
        """Возвратить количество избранных змеев."""
        return len(self.favorite_list())

    def _kite_key(self, kite):
        """Сформировать уникальный ключ змея."""
        return (kite.name, getattr(kite, "model", ""))

    def _kite_iter(self):
        """Итерироваться по доступным змеям."""
        try:
            return iter(kite.all_kites)
        except AttributeError:
            return iter([])
