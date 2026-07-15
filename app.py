from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

PRODUCT_FILES = {
    "Dairy": DATA_DIR / "dairy.txt",
    "Produce": DATA_DIR / "produce.txt",
    "Baked Goods": DATA_DIR / "baked_goods.txt",
    "Deli": DATA_DIR / "deli.txt"
}

COUPONS = {
    "SAVE10": 0.10,
    "SAVE20": 0.20,
    "SAVE30": 0.30
}

TAX_RATE = 0.06

products = {}
cart = []
users = {
    "bob": "1234",
    "charlie": "3456"
}


def read_product_data():
    products.clear()

    for category, filepath in PRODUCT_FILES.items():
        try:
            with filepath.open("r", encoding="utf-8") as file:
                products[category] = {}

                for line_number, line in enumerate(file, start=1):
                    line = line.strip()

                    if not line:
                        continue

                    try:
                        product_id, description, brand, price, expiration = line.split(",")

                        products[category][product_id.strip()] = {
                            "description": description.strip(),
                            "brand": brand.strip(),
                            "price": float(price.strip()),
                            "expiration": expiration.strip()
                        }

                    except ValueError:
                        print(
                            f"Skipping invalid data in {filepath.name}, "
                            f"line {line_number}."
                        )

        except FileNotFoundError:
            print(f"Could not find the product file: {filepath}")
            raise


def login():
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()

    if username in users and users[username] == password:
        print("Login successful.")
        return True

    print("Invalid login credentials.")
    return False


def show_menu():
    print("\nMenu Options")
    print("1. Purchase Dairy Products")
    print("2. Purchase Produce Products")
    print("3. Purchase Baked Goods")
    print("4. Purchase Deli Products")
    print("5. Update Cart")
    print("6. Checkout")
    print("7. Apply Coupon")
    print("8. Change Username")
    print("9. Change Password")
    print("10. Login")
    print("11. Exit")

    try:
        return int(input("Choose an option: "))
    except ValueError:
        print("Please enter a number from 1 through 11.")
        return 0


def add_to_cart(category):
    category_products = products.get(category, {})

    if not category_products:
        print(f"No products are available in the {category} category.")
        return

    print(f"\nAvailable {category} products:")

    for product_id, details in category_products.items():
        print(
            f"{product_id}: {details['description']} "
            f"| {details['brand']} "
            f"| ${details['price']:.2f}"
        )

    product_id = input("Enter product ID to add to cart: ").strip()

    if product_id not in category_products:
        print("Invalid product ID.")
        return

    item = category_products[product_id].copy()
    item["product_id"] = product_id
    item["category"] = category
    item["quantity"] = 1

    cart.append(item)

    print(f"{item['description']} has been added to the cart.")
    print("______________________________________")


def update_cart():
    if not cart:
        print("Your cart is empty.")
        return

    print("\nItems in your cart:")

    for index, item in enumerate(cart, start=1):
        quantity = item.get("quantity", 1)
        item_total = item["price"] * quantity

        print(
            f"{index}: {item['description']} "
            f"| Quantity: {quantity} "
            f"| Item total: ${item_total:.2f}"
        )

    try:
        item_index = int(
            input("Enter the number of the item to update: ")
        ) - 1

        if not 0 <= item_index < len(cart):
            print("Invalid item number.")
            return

        new_quantity = int(input("Enter the new quantity: "))

        if new_quantity < 1:
            print("Quantity must be at least 1.")
            return

        cart[item_index]["quantity"] = new_quantity
        print("Cart updated successfully.")

    except ValueError:
        print("Please enter a valid number.")


def apply_coupon():
    code = input("Enter coupon code: ").strip().upper()

    if code in COUPONS:
        print(f"Coupon applied: {int(COUPONS[code] * 100)}% off")
        return COUPONS[code]

    print("Invalid coupon code. No discount was applied.")
    return 0


def checkout():
    if not cart:
        print("Your cart is empty.")
        return

    print("\nCheckout Summary")

    subtotal = 0

    for item in cart:
        quantity = item.get("quantity", 1)
        item_total = item["price"] * quantity
        subtotal += item_total

        print(
            f"{item['description']} "
            f"x {quantity}: ${item_total:.2f}"
        )

    print(f"Subtotal: ${subtotal:.2f}")

    discount = apply_coupon()
    discount_amount = subtotal * discount
    discounted_total = subtotal - discount_amount
    tax_amount = discounted_total * TAX_RATE
    final_total = discounted_total + tax_amount

    print(f"Discount: ${discount_amount:.2f}")
    print(f"Tax: ${tax_amount:.2f}")
    print(f"Final total: ${final_total:.2f}")


def change_username():
    username = input("Enter current username: ").strip()
    password = input("Enter current password: ").strip()

    if username not in users or users[username] != password:
        print("Incorrect username or password.")
        return

    new_username = input("Enter new username: ").strip()

    if not new_username:
        print("Username cannot be blank.")
        return

    if new_username in users:
        print("That username is already in use.")
        return

    users[new_username] = users.pop(username)
    print("Username has been changed.")


def change_password():
    username = input("Enter current username: ").strip()
    password = input("Enter current password: ").strip()

    if username not in users or users[username] != password:
        print("Incorrect username or password.")
        return

    new_password = input("Enter new password: ").strip()

    if not new_password:
        print("Password cannot be blank.")
        return

    users[username] = new_password
    print("Password has been changed.")


def main():
    try:
        read_product_data()
    except FileNotFoundError:
        print("Please make sure all product files are inside the data folder.")
        return

    if not login():
        return

    while True:
        choice = show_menu()

        if choice == 1:
            add_to_cart("Dairy")
        elif choice == 2:
            add_to_cart("Produce")
        elif choice == 3:
            add_to_cart("Baked Goods")
        elif choice == 4:
            add_to_cart("Deli")
        elif choice == 5:
            update_cart()
        elif choice == 6:
            checkout()
        elif choice == 7:
            apply_coupon()
        elif choice == 8:
            change_username()
        elif choice == 9:
            change_password()
        elif choice == 10:
            login()
        elif choice == 11:
            print("Thank you for shopping at Grocery.")
            break
        elif choice != 0:
            print("Please choose a valid option from 1 through 11.")


if __name__ == "__main__":
    main()