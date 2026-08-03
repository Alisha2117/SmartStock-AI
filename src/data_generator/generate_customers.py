import random
import pandas as pd
from faker import Faker

from src.data_generator.master_data.indian_locations import INDIAN_LOCATIONS

fake = Faker("en_IN")


def generate_customers():

    customers = []

    TOTAL_CUSTOMERS = 10000

    genders = ["Male", "Female"]

    membership = ["Silver", "Gold", "Platinum"]

    for i in range(1, TOTAL_CUSTOMERS + 1):

        city, state = random.choice(INDIAN_LOCATIONS)

        customers.append({

            "Customer_ID": f"CUST{i:05}",

            "Customer_Name": fake.name(),

            "Gender": random.choice(genders),

            "Age": random.randint(18, 70),

            "City": city,

            "State": state,

            "Country": "India",

            "Membership": random.choice(membership),

            "Registration_Year": random.randint(2018, 2025)

        })

    df = pd.DataFrame(customers)

    df.to_csv("data/raw/customers.csv", index=False)

    print("\n✅ Customers Generated Successfully!")
    print(f"Total Customers : {len(df)}")

    return df