# Validated Requirements (board item: Project Requirements, WBS 1.2.1 / 1.2.3)

## Users and roles
| Role | Can do |
|---|---|
| Manager (store owner) | everything: users, products, shelves, thresholds, import |
| Staff | sign in, search products, record stock in/out, see alerts and dashboard |

## Functional requirements
| ID | Requirement | Priority | Acceptance criterion |
|---|---|---|---|
| FR-1 | Only authorised users can sign in | Must | AC-1 |
| FR-2 | Products have a unique stock code and the agreed attributes (item code, name, group, colour) | Must | AC-2 |
| FR-3 | Record stock-in and stock-out; quantity updates immediately | Must | AC-3 |
| FR-4 | Stock can never become negative; rejected movement does not change stock | Must | AC-4 |
| FR-5 | Each product is placed on one of 36 shelves (R01–R36) within shelf capacity | Must | AC-5 |
| FR-6 | Low / critical / out-of-stock alerts by configurable thresholds | Must | AC-6 |
| FR-7 | Import the existing Excel list with cleansing and reconciliation | Should | AC-7 |
| FR-8 | Dashboard with stock summary and shelf occupancy | Should | AC-8 (walkthrough) |

## Business rules confirmed with the store
- Thresholds follow the store's own stock statuses: **0** out of stock, **1–5** critical ("YETERSİZ STOK"), **6–25** low ("STOK AZ"), above 25 sufficient ("YETERLİ STOK").
- Shelf capacity is counted in units; default **150 units per shelf**, changeable per shelf.
- A product is stored on exactly one shelf.

## Out of scope (from the M1 Scope Statement)
E-commerce, accounting/POS, factory integration, barcode scanning, native mobile app.
