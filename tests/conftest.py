import os
import sys

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from inventory import db  # noqa: E402


@pytest.fixture
def conn():
    c = db.connect(":memory:")
    db.init_db(c)
    yield c
    c.close()


@pytest.fixture
def product(conn):
    from inventory.catalog import add_product
    add_product(conn, "100", "KOVA", "1009", "Kova ve Sepet", "BEYAZ", 10)
    return "100"
