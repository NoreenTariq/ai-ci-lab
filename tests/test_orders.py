from app.orders import total, apply_discount


def test_total():
    assert total([(2, 10), (1, 5)]) == 25


def test_discount():
    assert apply_discount(100, "SAVE10") == 90
    assert apply_discount(100, "NONE") == 100
