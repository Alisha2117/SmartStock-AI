import random
import pandas as pd

from src.data_generator.master_data.indian_locations import INDIAN_LOCATIONS


STORE_TYPES = [
    "Hypermarket",
    "Supermarket",
    "Express Store"
]


STORE_MANAGERS = [
    "Amit Sharma",
    "Priya Verma",
    "Rahul Singh",
    "Sneha Das",
    "Vikram Patel",
    "Neha Gupta",
    "Rohit Mishra",
    "Anjali Sahoo",
    "Arjun Kumar",
    "Pooja Nair"
]


def generate_stores():

    stores = []

    TOTAL_STORES = 100

    for i in range(1, TOTAL_STORES + 1):

        city, state = random.choice(INDIAN_LOCATIONS)

        stores.append({

            "Store_ID": f"STR{i:03}",

            "Store_Name": f"NovaMart {city}",

            "Store_Type": random.choice(STORE_TYPES),

            "City": city,

            "State": state,

            "Country": "India",

            "Manager": random.choice(STORE_MANAGERS),

            "Store_Size_sqft": random.randint(3000, 15000),

            "Opening_Year": random.randint(2012, 2025)

        })

    df = pd.DataFrame(stores)

    df.to_csv("data/raw/stores.csv", index=False)

    print("\n✅ Stores Generated Successfully!")
    print(f"Total Stores : {len(df)}")

    return df