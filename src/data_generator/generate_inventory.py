import random
import pandas as pd
import os


def generate_inventory():

    # Load products
    products = pd.read_csv("data/raw/products.csv")

    inventory = []

    for _, row in products.iterrows():

        current_stock = random.randint(20, 500)

        minimum_stock = random.randint(30, 80)

        maximum_stock = random.randint(400, 800)

        reorder_level = minimum_stock + random.randint(20, 50)

        inventory.append({

            "Product_ID": row["Product_ID"],
            "Product_Name": row["Product_Name"],
            "Category": row["Category"],
            "Current_Stock": current_stock,
            "Minimum_Stock": minimum_stock,
            "Maximum_Stock": maximum_stock,
            "Reorder_Level": reorder_level

        })

    df = pd.DataFrame(inventory)

    os.makedirs("data/raw", exist_ok=True)

    df.to_csv("data/raw/inventory.csv", index=False)

    print("=" * 50)
    print("Inventory Dataset Generated Successfully")
    print("=" * 50)
    print(df.head())
    print(f"\nTotal Products : {len(df)}")

    return df


if __name__ == "__main__":
    generate_inventory()