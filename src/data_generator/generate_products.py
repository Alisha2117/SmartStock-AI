import random
import pandas as pd

from src.data_generator.master_data.product_master import PRODUCT_MASTER


def generate_products():

    products = []

    product_id = 1

    for category, subcategories in PRODUCT_MASTER.items():

        for subcategory, details in subcategories.items():

            for brand in details["brands"]:

                for model in details["models"]:

                    cost = random.randint(100, 50000)

                    margin = random.uniform(0.15, 0.45)

                    selling_price = round(cost * (1 + margin), 2)

                    products.append({

                        "Product_ID": f"P{product_id:05}",

                        "Category": category,

                        "Subcategory": subcategory,

                        "Brand": brand,

                        "Product_Name": f"{brand} {model}",

                        "Cost_Price": cost,

                        "Selling_Price": selling_price,

                        "Profit_Margin": round(margin * 100, 2)

                    })

                    product_id += 1

    # Create DataFrame AFTER all products are generated
    df = pd.DataFrame(products)

    df.to_csv("data/raw/products.csv", index=False)

    print("\n✅ Products Generated Successfully!")
    print(f"Total Products : {len(df)}")

    return df