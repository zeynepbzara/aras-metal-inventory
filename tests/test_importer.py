import pandas as pd

from inventory import importer

ROWS = [
    # Stok Kodu, Mal Kodu, Ad, Grup, Renk, Giriş, Çıkış, Mevcut
    (1, "1009", "MİNİ KOVA ", "Kova ve Sepet", " MAT SİYAH", 100, 50, 50),
    (1, "1009", "MİNİ KOVA ", "Kova ve Sepet", " MAT SİYAH", 100, 50, 50),   # same product, second order
    (2, "2503", "VAZO", "Dekorasyon", "BEYAZ", 40, 0, "g hb"),               # invalid stock value
]


def make_df():
    return pd.DataFrame(ROWS, columns=list(importer.COLUMNS))


def test_cleaning():
    products, issues = importer.clean_dataframe(make_df())
    assert len(products) == 2
    assert products.iloc[0]["name"] == "MİNİ KOVA" and products.iloc[0]["color"] == "MAT SİYAH"
    assert products.iloc[1]["quantity"] == 40  # rebuilt from in - out
    assert any("invalid stock value" in i for i in issues)


def test_import_is_reconciled(conn):  # AC-7
    products, _ = importer.clean_dataframe(make_df())
    report = importer.import_products(conn, products)
    assert report["imported"] == 2 and report["balanced"]
    again = importer.import_products(conn, products)
    assert again["skipped_existing"] == 2 and again["balanced"]
