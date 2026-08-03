import random
import pandas as pd
from faker import Faker

from src.data_generator.master_data.supplier_categories import SUPPLIER_CATEGORIES
from src.data_generator.master_data.indian_locations import INDIAN_LOCATIONS

fake = Faker("en_IN")


def generate_suppliers():
    """
    Generate supplier master data for SmartStock AI.
    """

    suppliers = []
    supplier_id = 1

    for category, companies in SUPPLIER_CATEGORIES.items():

        for company in companies:

            city, state = random.choice(INDIAN_LOCATIONS)

            suppliers.append({
                "Supplier_ID": f"SUP{supplier_id:03}",
                "Supplier_Name": company,
                "Category": category,
                "Lead_Time_Days": random.randint(2, 15),
                "Reliability_Score": round(random.uniform(85, 99.9), 2),
                "Phone": fake.phone_number(),
                "Email": fake.company_email(),
                "City": city,
                "State": state,
                "Country": "India"
            })

            supplier_id += 1

    df = pd.DataFrame(suppliers)

    df.to_csv("data/raw/suppliers.csv", index=False)

    print("\n✅ Suppliers Generated Successfully!")
    print(f"Total Suppliers : {len(df)}")

    return df