# === Stage 15: Статусы записей ===
# Project: KiteLog
def lifecycle_status(kite):
    if not isinstance(kite, dict) or 'status' not in kite:
        return None
    return kite['status']


def set_status(kite, new_status):
    if not isinstance(kite, dict) or 'status' not in kite:
        raise ValueError("Змей не имеет идентификатора статуса")
    kite['status'] = new_status


def is_valid_transition(current, target):
    return target in ALLOWED_TRANSITIONS.get(current, set())


ALLOWED_TRANSITIONS = {
    'new': {'in_flight', 'stored', 'under_repair'},
    'in_flight': {'stored', 'under_repair', 'retired'},
    'stored': {'in_flight', 'under_repair'},
    'under_repair': {'stored', 'retired'},
    'retired': set(),
}


def get_valid_transitions_from(current):
    return sorted(ALLOWED_TRANSITIONS.get(current, set()))


def transition(kite, new_status):
    current = kite.get('status')
    if current is None:
        raise ValueError("У змея ещё не задан статус")
    if not is_valid_transition(current, new_status):
        raise ValueError(
            f"Недопустимый переход из '{current}' в '{new_status}'. "
            f"Допустимые: {get_valid_transitions_from(current)}"
        )
    set_status(kite, new_status)
    return kite['status']


def status_history(kite):
    if not isinstance(kite, dict) or 'status' not in kite:
        return []
    return [kite['status']]


def can_retire(kite):
    return kite.get('status') in ('in_flight', 'stored', 'under_repair')
