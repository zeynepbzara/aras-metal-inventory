import pytest

from inventory import stock


def test_stock_in_and_out(conn, product):  # AC-3
    assert stock.record_movement(conn, product, "IN", 5, "kerem") == 15
    assert stock.record_movement(conn, product, "OUT", 15, "kerem") == 0
    assert len(stock.movement_history(conn, product)) == 2


def test_negative_stock_rejected_and_quantity_unchanged(conn, product):  # AC-4
    with pytest.raises(stock.StockError):
        stock.record_movement(conn, product, "OUT", 11)
    assert conn.execute("SELECT quantity FROM products WHERE stock_code=?", (product,)).fetchone()[0] == 10
    assert stock.movement_history(conn, product) == []


@pytest.mark.parametrize("qty", [0, -3])
def test_quantity_must_be_positive(conn, product, qty):
    with pytest.raises(stock.StockError):
        stock.record_movement(conn, product, "IN", qty)


def test_unknown_product(conn):
    with pytest.raises(stock.StockError):
        stock.record_movement(conn, "999", "IN", 1)
