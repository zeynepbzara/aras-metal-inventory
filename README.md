# Aras Metal Inventory & Order Management System (MVP)

Term project for **SEN4100 – Software Project Management**.
A small web application for the Aras Metal store (Eminönü, Istanbul) to replace the Excel stock list:
product catalog, stock in/out with no negative stock, 36-shelf mapping, low-stock alerts and a dashboard.

**Team:** Kerem Akkaya (PM & Backend) · Sena Nur Güder (Frontend & UI/UX) · Zeynep Buse Zara (Systems Analyst & QA)

## Run on your computer (Anaconda)
```bash
pip install -r requirements.txt
streamlit run app.py
```
The app opens at http://localhost:8501. First sign-in: `admin` / `aras2026`.
Then open **Data Import** and upload the store's Excel file.

## Run the tests
```bash
python -m pytest -q
```

## Branching model (Git Flow, simplified)
- `main` – released versions only (tags `v0.1`, `v1.0`)
- `develop` – integration branch; every feature is merged here by pull request
- `feature/<board-item>` – one branch per GitHub Projects board item
- Every pull request is reviewed by another team member before merge.

## Structure
| Folder | Content |
|---|---|
| `inventory/` | business logic (database, auth, catalog, stock, shelves, alerts, import) |
| `pages/` | Streamlit pages, one per board item |
| `tests/` | automated tests for acceptance criteria AC-1 … AC-7 |
| `docs/` | requirements, database design, user guide |

Real store data is **not** stored in this repository (`data/` is ignored).
