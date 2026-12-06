import pytest

from app.inventory import add_stock, low_stock, remove_stock


@pytest.mark.core
def test_add_stock_new_item():
    assert add_stock({}, "pen", 10) == 10


@pytest.mark.core
def test_add_stock_existing():
    assert add_stock({"pen": 5}, "pen", 3) == 8


@pytest.mark.core
def test_remove_stock():
    assert remove_stock({"pen": 10}, "pen", 4) == 6


def test_remove_stock_too_much_raises():
    with pytest.raises(ValueError):
        remove_stock({"pen": 2}, "pen", 5)


def test_remove_stock_missing_item_raises():
    with pytest.raises(ValueError):
        remove_stock({}, "pen", 1)


def test_low_stock():
    result = low_stock({"pen": 2, "book": 10, "pencil": 1}, 5)
    assert sorted(result) == ["pen", "pencil"]
