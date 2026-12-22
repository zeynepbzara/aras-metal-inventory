# Aras Metal Inventory & Order Management System

## 1. Project Overview

The Aras Metal Inventory & Order Management System is a web-based application developed as part of the SEN4100 – Software Project Management term project.

The main purpose of this project is to replace the store's Excel-based inventory tracking process with a centralized system that improves stock visibility, product management, and inventory control.

The system is designed for Aras Metal, located in Eminönü, Istanbul.

## 2. Main Features

- Product catalog and inventory tracking.
- Stock-in and stock-out operations.
- Stock validation to prevent negative inventory.
- Shelf mapping across 36 storage shelves.
- Low-stock alerts.
- Inventory dashboard.
- Excel-based product data import.

## 3. Team Members and Responsibilities

| Team Member | Responsibility |
|---|---|
| Kerem Akkaya | Project Management & Backend Development |
| Sena Nur Güder | Frontend Development & UI/UX |
| Zeynep Buse Zara | Systems Analysis & Quality Assurance |

## 4. Technologies Used

- Python
- Streamlit
- SQLite
- Pandas
- Pytest
- Git and GitHub

## 5. Repository Structure

| Directory / File | Description |
|---|---|
| `app.py` | Main application entry point |
| `inventory/` | Core business logic |
| `pages/` | Application interface pages |
| `tests/` | Automated test cases |
| `docs/` | Project documentation |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Files excluded from version control |

## 6. Installation and Setup

### Prerequisites

- Python
- pip
- Git

### Clone the Repository

```bash
git clone https://github.com/zeynepbzara/aras-metal-inventory.git
cd aras-metal-inventory
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
streamlit run app.py
```

The application is normally available at:

`http://localhost:8501`

## 7. Testing and Quality Assurance

Automated tests are maintained in the `tests/` directory.

Run the test suite using:

```bash
python -m pytest -q
```

Testing focuses on the system's main acceptance criteria and core inventory operations.

## 8. Version Control and Collaboration

The project follows a simplified Git Flow branching strategy.

- `main`: Released versions.
- `develop`: Integration branch.
- `feature/<board-item>`: Individual feature development branches.

Pull Requests are used to review and integrate changes. Team members review contributions before merging.

## 9. Data Management

The application supports importing inventory information from Excel files.

The original dataset contained 900 order records and 172 unique products. Following data cleaning, all 172 unique products were successfully imported with zero rejected product records.

Real store data is not stored in this repository.

## 10. Project Documentation

Additional project documentation is maintained in the `docs/` directory.

This includes requirements, database design, and user guidance.

## 11. Release History

The project includes the following releases:

- v0.1.0-alpha – Sprint 2 (pre-release; originally tagged v0.1)
- v1.0.0 – Sprint 3 / final MVP (originally tagged v1.0)
- v1.0.1 – fix of defect D-1

Refer to the GitHub Releases section for release details and version history.

## 12. Project Scope

This project represents a Minimum Viable Product (MVP) developed for the Aras Metal inventory management process.

The system focuses on product tracking, stock operations, shelf organization, and inventory visibility.


## 13. Definition of Done (DoD)

A task is considered complete when all of the following conditions are met:

1. The change belongs to a backlog item with a WBS code and a GitHub issue; the pull request names the issue.
2. It enters `develop` only through a pull request approved by another member (four-eyes rule, enforced by branch protection).
3. All automated tests pass; every new business rule has tests below, at and above its limit.
4. Statement coverage of the `inventory/` package is at least 70% (`pytest --cov=inventory`; currently 83%).
5. No store data (`.xlsx`, `.db`) and no secrets are committed.
6. Branch name and commit message follow the conventions in this README.
  
7. The acceptance criterion is shown on the running application.
   
## 14. Setup and Run

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements-lock.txt
pytest --cov=inventory
streamlit run app.py
```

`requirements-lock.txt` pins the exact version of every dependency, so every evaluator gets the same environment. On first start, sign in as `admin` and import the store's Excel file on the Data Import page.
