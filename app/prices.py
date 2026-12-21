def subtotal(items):
    return sum(i["price"] * i["qty"] for i in items)


def with_tax(items, rate):
    return subtotal(items) * (1 + rate)
