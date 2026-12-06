def add_stock(stock, item, qty):
    """Add qty to stock for item and return new quantity."""
    stock[item] = stock.get(item, 0) + qty
    return stock[item]


def remove_stock(stock, item, qty):
    """Remove qty from stock, raise ValueError if not enough."""
    if stock.get(item, 0) < qty:
        raise ValueError("Not enough stock")
    stock[item] -= qty
    return stock[item]


def low_stock(stock, threshold):
    """Return list of items with quantity below threshold."""
    return [item for item, qty in stock.items() if qty < threshold]
