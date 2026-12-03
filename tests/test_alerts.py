import pytest

from inventory import alerts, catalog


@pytest.mark.parametrize("qty,expected", [(0, "OUT OF STOCK"), (5, "CRITICAL"), (6, "LOW"), (25, "LOW"), (26, "OK")])
def test_status_below_at_above_thresholds(qty, expected):  # AC-6
    assert alerts.stock_status(qty, 5, 25) == expected


def test_alert_list_and_thresholds(conn):
    catalog.add_product(conn, "1", "A", quantity=0)
    catalog.add_product(conn, "2", "B", quantity=30)
    assert [a["stock_code"] for a in alerts.alerts(conn)] == ["1"]
    alerts.set_thresholds(conn, 10, 40)
    assert len(alerts.alerts(conn)) == 2


def test_invalid_thresholds(conn):
    with pytest.raises(ValueError):
        alerts.set_thresholds(conn, 30, 10)
