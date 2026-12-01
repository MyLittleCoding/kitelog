# === Stage 12: Слияние записей ===
# Project: KiteLog
class Field:
    def __init__(self, name, type):
        self.name = name
        self.type = type

    def evaluate(self, values):
        if self.type == "winner":
            return max(values, key=values.get)
        elif self.type == "min":
            return min(values)
        elif self.type == "max":
            return max(values)
        elif self.type == "equal":
            return sum(values)


class KiteRecord:
    def __init__(self, name, type, wingspan, wind):
        self.name = name
        self.type = type
        self.wingspan = wingspan
        self.wind = wind
        self.fields = {}

    def add_field(self, field):
        self.fields[field.name] = field

    def values(self, field_name):
        return self.fields[field_name].evaluate([self, ])


def merge_records(records):
    if not records:
        return None
    if len(records) == 1:
        return records[0]

    merged = KiteRecord("merged", "merged", None, None)

    for record in records:
        for field_name, field in record.fields.items():
            if field_name not in merged.fields:
                merged.fields[field_name] = field
            else:
                merged.fields[field_name] = Field(field.name, field.type)
                merged.fields[field_name].type = "winner"
                merged.fields[field_name].winner_selector = field.type

    return merged


def merge_and_select(records, field_name, selection_type):
    merged = merge_records(records)
    if merged is None:
        return None
    if field_name not in merged.fields:
        return None
    return merged.fields[field_name].evaluate([records[0], records[1]])


if __name__ == "__main__":
    kite1 = KiteRecord("Eagle", "delta", 120, 5)
    kite2 = KiteRecord("Hawk", "diamond", 90, 3)

    kite1.add_field(Field("strength", "winner"))
    kite2.add_field(Field("strength", "winner"))

    kite1.add_field(Field("wingspan", "min"))
    kite2.add_field(Field("wingspan", "min"))

    winner = merge_and_select([kite1, kite2], "strength", "winner")
    print("Winner:", winner)

    smallest = merge_and_select([kite1, kite2], "wingspan", "min")
    print("Smallest wingspan:", smallest)
