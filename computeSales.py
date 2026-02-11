import sys
import json


def main():
    """Main function."""
    # REQ-1: Receive two JSON files as parameters from command line
    # REQ-5: Minimum format: python computeSales.py catalogue.json sales.json
    if len(sys.argv) != 3:
        print("Usage: python computeSales.py "
              "<priceCatalogue.json> <salesRecord.json>")
        sys.exit(1)

    catalogue_file = sys.argv[1]
    sales_file = sys.argv[2]

    # REQ-1, REQ-3: Load price catalogue JSON with error handling
    try:
        with open(catalogue_file, 'r', encoding='utf-8') as file:
            price_catalogue = json.load(file)
    except (OSError, json.JSONDecodeError) as e:
        print(f"ERROR: Failed to load catalogue file '{catalogue_file}': {e}")
        sys.exit(1)

    # REQ-1, REQ-3: Load sales record JSON with error handling
    try:
        with open(sales_file, 'r', encoding='utf-8') as file:
            sales_records = json.load(file)
    except (OSError, json.JSONDecodeError) as e:
        print(f"ERROR: Failed to load sales file '{sales_file}': {e}")
        sys.exit(1)

    print(f"Loaded {len(price_catalogue)} products from catalogue")
    print(f"Loaded {len(sales_records)} sales records")


if __name__ == "__main__":
    main()
