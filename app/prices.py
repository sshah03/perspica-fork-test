def discounted(price, discount):
    return round(price * (1 - discount), 2)


def total(items, discount):
    return sum(discounted(i["price"], discount) * i["qty"] for i in items)


def with_tax(items, rate, discount=0):
    return total(items, discount) * (1 + rate)
