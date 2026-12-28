from src.data_generator.generate_inventory import generate_inventory
from src.data_generator.generate_suppliers import generate_suppliers
from src.data_generator.generate_products import generate_products
from src.data_generator.generate_stores import generate_stores
from src.data_generator.generate_customers import generate_customers
from src.data_generator.generate_sales import generate_sales


def main():

    print("=" * 60)
    print("🚀 SmartStock AI")
    print("=" * 60)

    print("\nGenerating Suppliers...")
    generate_suppliers()

    print("\nGenerating Products...")
    generate_products()
    generate_inventory()

    print("\nGenerating Stores...")
    generate_stores()

    print("\nGenerating Customers...")
    generate_customers()

    print("\nGenerating Sales...")
    generate_sales()
    
    print("\n🎉 Master Data Generation Completed!")
    

if __name__ == "__main__":
    main()