# ByteBites — Revised UML-Style Class Diagram

> Derived from `ByteBites_Design_Reference.md` behavioral rules and the client feature spec.

---

## Class Diagram

```
┌──────────────────────────────────────────┐
│                 Customer                 │
├──────────────────────────────────────────┤
│ - name: str                              │
│ - customer_id: str                       │
│ - purchase_history: list[str]            │
├──────────────────────────────────────────┤
│ + is_registered() -> bool                │
│ + add_to_history(item_name: str)         │
│ + view_purchase_history() -> list[str]   │
└──────────────────────────────────────────┘
          │
          │ 1 places
          │
          ▼ *
┌──────────────────────────────────────────┐
│               Transaction                │
├──────────────────────────────────────────┤
│ - customer: Customer                     │
│ - items: list[FoodItem]                  │
├──────────────────────────────────────────┤
│ + add_item(item: FoodItem)               │
│ + compute_total() -> float               │
│ + complete() -> bool                     │
│   # validates items non-empty,           │
│   # records in customer history          │
└──────────────────────────────────────────┘
          │
          │ * selects from
          │
          ▼ *
┌──────────────────────────────────────────┐
│                FoodItem                  │
├──────────────────────────────────────────┤
│ - name: str                              │
│ - price: float          [must be > 0]    │
│ - category: str                          │
│ - popularity_rating: float               │
├──────────────────────────────────────────┤
│ + get_details() -> str                   │
│ + validate_price() -> bool               │
└──────────────────────────────────────────┘
          ▲
          │ * stored in (read-only access)
          │
┌──────────────────────────────────────────┐
│                  Menu                    │
├──────────────────────────────────────────┤
│ - items: list[FoodItem]                  │
├──────────────────────────────────────────┤
│ + add_item(item: FoodItem)               │
│ + get_all_items() -> list[FoodItem]      │
│ + filter_by_category(                    │
│       category: str) -> list[FoodItem]   │
└──────────────────────────────────────────┘
```

---

## Class Descriptions

### 1. Customer
A registered user of the ByteBites system. Only valid, registered customers
may browse items, place orders, or view history. Each customer has a unique
identity; their history is updated after every completed transaction.

| Member                  | Type      | Constraint / Description                           |
|-------------------------|-----------|----------------------------------------------------|
| name                    | str       | Customer display name; must be non-empty           |
| customer_id             | str       | Unique identifier per customer                     |
| purchase_history        | list[str] | Item names recorded after each completed order     |
| is_registered()         | method    | Returns True only when name and id are non-empty   |
| add_to_history()        | method    | Appends item name; called by Transaction.complete()|
| view_purchase_history() | method    | Returns a copy of history (no mutation)            |

---

### 2. FoodItem
A single item available for purchase. All four attributes are required and
must remain consistent across the system. Price must be a positive numeric
value and is validated before any transaction processes it.

| Member            | Type   | Constraint / Description                           |
|-------------------|--------|----------------------------------------------------|
| name              | str    | Display name (e.g. "Spicy Burger")                 |
| price             | float  | Must be > 0; validated before processing           |
| category          | str    | e.g. "Drinks", "Desserts", "Main Courses"          |
| popularity_rating | float  | Numeric score; informational only                  |
| get_details()     | method | Returns formatted string of all fields             |
| validate_price()  | method | Returns True if price > 0                          |

---

### 3. Menu
The central source of truth for all available food items. Filtering and
retrieval never modify the underlying item list — they return new lists only.

| Member               | Type           | Constraint / Description                      |
|----------------------|----------------|-----------------------------------------------|
| items                | list[FoodItem] | Master collection; not mutated by queries     |
| add_item()           | method         | Adds a validated FoodItem to the collection   |
| get_all_items()      | method         | Returns a copy of the full item list          |
| filter_by_category() | method         | Returns matching items without altering items |

---

### 4. Transaction
Belongs to exactly one customer. Must contain at least one item before it
can be completed. On completion it computes the total cost and permanently
records the purchase in the customer's history.

| Member          | Type           | Constraint / Description                                    |
|-----------------|----------------|-------------------------------------------------------------|
| customer        | Customer       | Must be a registered customer (is_registered() == True)     |
| items           | list[FoodItem] | At least one item required to complete                      |
| add_item()      | method         | Appends a FoodItem; validates price > 0 before adding       |
| compute_total() | method         | Sums all item prices; returns float                         |
| complete()      | method         | Guards against empty items; calls customer.add_to_history() |

---

## Relationships

| Relationship               | Type        | Multiplicity | Notes                                              |
|----------------------------|-------------|--------------|----------------------------------------------------|
| Customer → Transaction     | Association | 1 to many    | One customer can have many transactions            |
| Transaction → FoodItem     | Association | many to many | A transaction holds >= 1 items; items reused freely|
| Menu → FoodItem            | Aggregation | 1 to many    | Menu is the authoritative source; items not copied |
| Transaction reads from Menu| Dependency  | —            | Customer browses Menu, selects items for Transaction|

---

## Key Business Rules (from Design Reference)

- A transaction **cannot be completed** if no items have been selected.
- After a transaction completes, the purchase is **permanently** added to the customer's history.
- Filtering and retrieval of food items must **not modify** the original Menu data.
- All **monetary values must be positive** and validated before processing.
- Only **registered customers** may browse, order, or view history.
- Each customer must have a **unique identity**.
- The Menu is the **single source of truth** for all food items.
