import pytest

from inventory import catalog, shelves


def test_assign_and_overview(conn, product):  # AC-5
    shelves.assign_product(conn, product, "R01")
    r01 = [s for s in shelves.shelf_overview(conn) if s["code"] == "R01"][0]
    assert r01["used"] == 10 and r01["products"] == 1


def test_over_capacity_rejected(conn):
    conn.execute("UPDATE shelves SET capacity = 20 WHERE code = 'R02'")
    catalog.add_product(conn, "A", "TEPSİ", quantity=15)
    catalog.add_product(conn, "B", "VAZO", quantity=10)
    shelves.assign_product(conn, "A", "R02")
    with pytest.raises(shelves.ShelfError):
        shelves.assign_product(conn, "B", "R02")


def test_unknown_shelf(conn, product):
    with pytest.raises(shelves.ShelfError):
        shelves.assign_product(conn, product, "R99")


def test_auto_assign_places_all(conn, product):
    placed, failed = shelves.auto_assign(conn)
    assert placed == 1 and failed == []
