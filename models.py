# ByteBites Models
#
# Customer    - A registered user with a unique identity and purchase history.
# FoodItem    - A single menu item with name, price, category, and popularity rating.
# Menu        - The central catalog of all food items; supports category filtering.
# Transaction - A single order belonging to one customer; computes total cost on completion.


class Customer:
    def __init__(self, name: str, customer_id: str):
        self.name = name
        self.customer_id = customer_id
        self.purchase_history: list[str] = []

    def is_registered(self) -> bool:
        return bool(self.name) and bool(self.customer_id)

    def add_to_history(self, item_name: str):
        self.purchase_history.append(item_name)

    def view_purchase_history(self) -> list[str]:
        return list(self.purchase_history)


class FoodItem:
    def __init__(self, name: str, price: float, category: str, popularity_rating: float):
        self.name = name
        self.price = price
        self.category = category
        self.popularity_rating = popularity_rating

    def validate_price(self) -> bool:
        return self.price > 0

    def get_details(self) -> str:
        return (
            f"{self.name} | ${self.price:.2f} | "
            f"{self.category} | Rating: {self.popularity_rating}"
        )


class Menu:
    def __init__(self):
        self.items: list[FoodItem] = []

    def add_item(self, item: FoodItem):
        if item.validate_price():
            self.items.append(item)

    def get_all_items(self) -> list[FoodItem]:
        return list(self.items)

    def filter_by_category(self, category: str) -> list[FoodItem]:
        return [item for item in self.items if item.category == category]


class Transaction:
    def __init__(self, customer: Customer):
        if not customer.is_registered():
            raise ValueError("Customer must be registered to place a transaction.")
        self.customer = customer
        self.items: list[FoodItem] = []

    def add_item(self, item: FoodItem):
        if item.validate_price():
            self.items.append(item)

    def compute_total(self) -> float:
        return sum(item.price for item in self.items)

    def complete(self) -> bool:
        if not self.items:
            return False
        for item in self.items:
            self.customer.add_to_history(item.name)
        return True
