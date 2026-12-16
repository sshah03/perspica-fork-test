# Prices for a cart.
def total(items):
    return sum(i["price"] * i["qty"] for i in items)


def with_tax(items, rate):
    return total(items) * (1 + rate)
