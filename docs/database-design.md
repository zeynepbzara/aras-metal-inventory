# Database Design (board item: Database Design, WBS 1.2.2)

**Technology:** Python 3 · Streamlit (web UI) · SQLite (single-file database) – free, no hosting cost (zero-cash budget).

## Entity-relationship model
```
users (id PK, username UNIQUE, password_hash, role)

shelves (code PK  R01..R36, capacity > 0)
   1
   |  holds
   n
products (stock_code PK, item_code, name, product_group, color,
          quantity >= 0, shelf_code FK -> shelves.code)
   1
   |  has
   n
stock_movements (id PK, stock_code FK -> products, movement IN/OUT,
                 quantity > 0, username, note, created_at)

settings (key PK, value)   -- alert thresholds
```

## Integrity rules in the schema
- `CHECK (quantity >= 0)` on products – the database itself blocks negative stock (risk R5).
- `CHECK (movement IN ('IN','OUT'))`, `CHECK (quantity > 0)` on movements.
- Foreign keys are switched on (`PRAGMA foreign_keys = ON`).
- A stock movement and the quantity update run in **one transaction**.
- Passwords are stored as salted PBKDF2-SHA256 hashes.
