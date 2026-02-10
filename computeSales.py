import sys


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

    print(f"Price catalogue file: {catalogue_file}")
    print(f"Sales record file: {sales_file}")


if __name__ == "__main__":
    main()
