import pytest

from inventory import catalog


def test_unique_stock_code(conn, product):  # AC-2
    with pytest.raises(ValueError):
        catalog.add_product(conn, product, "ANOTHER")


def test_required_fields(conn):
    with pytest.raises(ValueError):
        catalog.add_product(conn, "", "KOVA")
    with pytest.raises(ValueError):
        catalog.add_product(conn, "200", "  ")


def test_search_and_update(conn, product):
    assert len(catalog.search_products(conn, "kov")) == 1
    assert len(catalog.search_products(conn, "1009")) == 1
    catalog.update_product(conn, product, color="SİYAH")
    assert catalog.get_product(conn, product)["color"] == "SİYAH"
