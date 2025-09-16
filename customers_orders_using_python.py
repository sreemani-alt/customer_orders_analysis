# ===============================
# Customer Orders Analysis Project
# ===============================

orders = [
    {"order_id": 1, "customer": "Alice", "category": "Electronics", "product": "Laptop", "amount": 1200},
    {"order_id": 2, "customer": "Bob", "category": "Clothing", "product": "T-Shirt", "amount": 25},
    {"order_id": 3, "customer": "Alice", "category": "Home Essentials", "product": "Vacuum Cleaner", "amount": 150},
    {"order_id": 4, "customer": "Charlie", "category": "Electronics", "product": "Headphones", "amount": 100},
    {"order_id": 5, "customer": "Bob", "category": "Clothing", "product": "Jeans", "amount": 60},
    {"order_id": 6, "customer": "Diana", "category": "Home Essentials", "product": "Microwave", "amount": 200},
    {"order_id": 7, "customer": "Charlie", "category": "Electronics", "product": "Smartphone", "amount": 800},
    {"order_id": 8, "customer": "Alice", "category": "Clothing", "product": "Jacket", "amount": 120},
    {"order_id": 9, "customer": "Diana", "category": "Electronics", "product": "Tablet", "amount": 400},
    {"order_id": 10, "customer": "Ethan", "category": "Home Essentials", "product": "Blender", "amount": 75}
]

print(" Data Set created successfully!")
print(" Total number of orders:", len(orders))


def get_customer_spending(orders):
    spending = {}
    for order in orders:
        spending[order["customer"]] = spending.get(order["customer"], 0) + order["amount"]
    return spending


def get_product_count(orders):
    product_count = {}
    for order in orders:
        product_count[order["product"]] = product_count.get(order["product"], 0) + 1
    return product_count


def get_category_revenue(orders):
    category_revenue = {}
    for order in orders:
        category_revenue[order["category"]] = category_revenue.get(order["category"], 0) + order["amount"]
    return category_revenue


customer_spending = get_customer_spending(orders)
product_count = get_product_count(orders)
category_revenue = get_category_revenue(orders)

top_customer = max(customer_spending, key=customer_spending.get)
top_category = max(category_revenue, key=category_revenue.get)


print("\n Total Spending per Customer:")
for customer, total in customer_spending.items():
    print(f" - {customer}: ${total}")

print("\n Most Popular Products:")
for product, count in product_count.items():
    print(f" - {product}: {count} orders")

print("\n Revenue by Category:")
for category, revenue in category_revenue.items():
    print(f" - {category}: ${revenue}")

print("\n Insights:")
print(f" - Top customer is {top_customer} with total spending of ${customer_spending[top_customer]}")
print(f" - Most profitable category is {top_category} with revenue of ${category_revenue[top_category]}")
