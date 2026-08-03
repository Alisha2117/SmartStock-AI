import random
from datetime import datetime, timedelta

import pandas as pd


def generate_sales():

    products = pd.read_csv("data/raw/products.csv")
    customers = pd.read_csv("data/raw/customers.csv")
    stores = pd.read_csv("data/raw/stores.csv")

    TOTAL_SALES = 5000

    payment_methods = [
        "UPI",
        "Cash",
        "Credit Card",
        "Debit Card"
    ]

    sales_channels = [
        "Store",
        "Online"
    ]

    start_date = datetime(2023, 1, 1)
    end_date = datetime(2025, 12, 31)

    sales = []

    for i in range(1, TOTAL_SALES + 1):

        product = products.sample().iloc[0]
        customer = customers.sample().iloc[0]
        store = stores.sample().iloc[0]

        quantity = random.randint(1, 5)

        unit_price = float(product["Selling_Price"])

        discount = random.choice([0, 5, 10, 15])

        subtotal = quantity * unit_price

        discount_amount = subtotal * discount / 100

        total = subtotal - discount_amount

        random_days = random.randint(
            0,
            (end_date - start_date).days
        )

        sale_date = start_date + timedelta(days=random_days)

        sales.append({

            "Invoice_ID": f"INV{i:06}",

            "Sale_Date": sale_date.strftime("%Y-%m-%d"),

            "Customer_ID": customer["Customer_ID"],

            "Store_ID": store["Store_ID"],

            "Product_ID": product["Product_ID"],

            "Quantity": quantity,

            "Unit_Price": round(unit_price, 2),

            "Discount_Percent": discount,

            "Total_Amount": round(total, 2),

            "Payment_Method": random.choice(payment_methods),

            "Sales_Channel": random.choice(sales_channels)

        })

    df = pd.DataFrame(sales)

    df.to_csv("data/raw/sales.csv", index=False)

    print("\n✅ Sales Generated Successfully!")
    print(f"Total Sales : {len(df)}")

    return df