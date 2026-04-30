import pandas as pd
import random
from datetime import datetime, timedelta
import os

output_path = "../local_data/files/"
os.makedirs(output_path, exist_ok=True)

# ----------------------------
# 1. PRODUCTS (DIMENSION)
# ----------------------------
products = []

for i in range(1, 51):
    products.append({
        "product_id": i,
        "product_name": f"Product_{i}",
        "category": random.choice(["Electronics", "Clothing"]),
        "price": random.randint(100, 5000),
        "last_updated": datetime.now().date()
    })

df_products = pd.DataFrame(products)
df_products.to_csv(output_path + "products.csv", index=False)

print("✅ products.csv generated")


# ----------------------------
# 2. SALES (FACT TABLE)
# ----------------------------
sales = []

for i in range(1, 201):
    product_id = random.randint(1, 50)
    quantity = random.randint(1, 5)
    price = random.randint(100, 5000)

    sale_date = datetime.now() - timedelta(days=random.randint(0, 5))

    record = {
        "sale_id": i,
        "product_id": product_id,
        "customer_id": random.randint(1, 100),
        "quantity": quantity,
        "price": price,
        "total_amount": quantity * price,
        "sale_date": sale_date.strftime("%Y-%m-%d"),
        "last_updated": datetime.now().isoformat()
    }

    #  Late arriving data (10%)
    if random.random() < 0.1:
        record["sale_date"] = "2026-04-10"

    # Bad data (nulls)
    if random.random() < 0.05:
        record["total_amount"] = None

    sales.append(record)

df_sales = pd.DataFrame(sales)
df_sales.to_csv(output_path + "sales_daily.csv", index=False)

print("✅ sales_daily.csv generated")