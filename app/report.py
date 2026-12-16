from app.prices import total, with_tax


def summary(items):
    return f"{total(items):.2f} ({with_tax(items, 0.2):.2f} with tax)"
