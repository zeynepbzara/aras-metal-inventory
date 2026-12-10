# Test Report (board item: Testing&Documentation, WBS 1.5.1 / 1.5.2)

Command: `python -m pytest -q`

| Acceptance criterion | Test file | Result |
|---|---|---|
| AC-1 Only authorised users sign in | tests/test_auth.py | pass |
| AC-2 Unique stock code, required fields | tests/test_catalog.py | pass |
| AC-3 Stock in/out updates quantity, movement logged | tests/test_stock.py | pass |
| AC-4 Negative stock rejected, quantity unchanged | tests/test_stock.py, tests/test_db.py | pass |
| AC-5 36 shelves, capacity enforced | tests/test_db.py, tests/test_shelves.py | pass |
| AC-6 Alerts below / at / above thresholds | tests/test_alerts.py | pass |
| AC-7 Import cleansing and reconciliation | tests/test_importer.py | pass |
| AC-8 Store walkthrough | manual, in Week 13 | planned |

Integration run with the store's Excel file: 900 order rows → 172 products, 172 imported, 0 rejected (balanced);
1 invalid stock value repaired (stock code 120), 58 text values trimmed; all 172 products placed on the 36 shelves.

## Defects found in integrated testing

| ID | Found | Description | Severity | Fix |
|---|---|---|---|---|
| D-1 | 10 Dec 2026, screen walkthrough of v1.0 | Data Import page printed a line of source code under the reconciliation result (Streamlit displayed a one-line `if/else` expression). The reconciliation itself was correct. | Minor (display only) | Branch `fix/data-import-message`, released as v1.0.1 |
