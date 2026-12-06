def total(items):
    return sum(q * p for q, p in items)


def apply_discount(amount, code):
    if code == "SAVE10":
        return amount * 0.9
    return amount
