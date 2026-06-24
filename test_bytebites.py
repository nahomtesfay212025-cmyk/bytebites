from models import Customer, FoodItem, Menu, Transaction


def test_customer_creation():
    customer = Customer(name="Alice", customer_id="C001")
    assert customer.name == "Alice"
    assert customer.purchase_history == []


def test_food_item_fields():
    item = FoodItem(name="Spicy Burger", price=8.99, category="Main Courses", popularity_rating=4.7)
    assert item.name == "Spicy Burger"
    assert item.price == 8.99
    assert item.category == "Main Courses"
    assert item.popularity_rating == 4.7


def test_menu_stores_multiple_items():
    menu = Menu()
    menu.add_item(FoodItem("Spicy Burger", 8.99, "Main Courses", 4.7))
    menu.add_item(FoodItem("Large Soda",   2.49, "Drinks",       4.2))
    menu.add_item(FoodItem("Chocolate Cake", 3.99, "Desserts",   4.5))
    assert len(menu.get_all_items()) == 3


def test_menu_filter_by_category():
    menu = Menu()
    menu.add_item(FoodItem("Spicy Burger",   8.99, "Main Courses", 4.7))
    menu.add_item(FoodItem("Large Soda",     2.49, "Drinks",       4.2))
    menu.add_item(FoodItem("Chocolate Cake", 3.99, "Desserts",     4.5))
    drinks = menu.filter_by_category("Drinks")
    assert len(drinks) == 1
    assert drinks[0].name == "Large Soda"


def test_transaction_holds_selected_items():
    customer = Customer(name="Alice", customer_id="C001")
    burger = FoodItem("Spicy Burger", 8.99, "Main Courses", 4.7)
    soda   = FoodItem("Large Soda",   2.49, "Drinks",       4.2)
    order  = Transaction(customer=customer)
    order.add_item(burger)
    order.add_item(soda)
    assert len(order.items) == 2
    assert order.items[0].name == "Spicy Burger"
    assert order.items[1].name == "Large Soda"


test_customer_creation()
print("test_customer_creation passed.")

test_food_item_fields()
print("test_food_item_fields passed.")

test_menu_stores_multiple_items()
print("test_menu_stores_multiple_items passed.")

test_menu_filter_by_category()
print("test_menu_filter_by_category passed.")

test_transaction_holds_selected_items()
print("test_transaction_holds_selected_items passed.")
