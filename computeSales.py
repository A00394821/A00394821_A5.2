"""
Program: computeSales.py
Description: Computes total sales from product catalogue and sales records.
"""
# pylint: disable=invalid-name
# Filename required by assignment (Req 4) despite PEP 8 snake_case convention

import sys
import json
import time


def build_price_dict(catalogue):
    """REQ-2: Create price lookup dictionary from catalogue."""
    prices = {}
    for product in catalogue:
        prices[product['title']] = product['price']
    return prices


def compute_total_sales(sales_records, prices):
    """REQ-2: Compute total cost for all sales.
    REQ-3: Handle invalid data (products not in catalogue).
    """
    total = 0.0
    for sale in sales_records:
        product_name = sale['Product']
        quantity = sale['Quantity']

        # REQ-3: Check if product exists in catalogue
        if product_name not in prices:
            print(f"ERROR: Product '{product_name}' not found in catalogue. "
                  f"Skipping sale.")
            continue

        total += quantity * prices[product_name]
    return total


def output_results(total_cost, elapsed_time):
    """REQ-2: Output results to screen and file in human-readable format.
    REQ-7: Include elapsed time in results.
    """
    separator = "=" * 50
    results = [
        separator,
        "SALES COMPUTATION RESULTS",
        separator,
        f"Total Sales: ${total_cost:,.2f}",
        f"Elapsed Time: {elapsed_time:.6f} seconds",
        separator
    ]

    # Print to screen
    print()
    for line in results:
        print(line)

    # Write to file
    with open("SalesResults.txt", 'w', encoding='utf-8') as output_file:
        for line in results:
            output_file.write(line + "\n")


def main():
    """Main function."""
    # REQ-7: Start time tracking
    start_time = time.time()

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
    except (OSError, json.JSONDecodeError) as error:
        print(f"ERROR: Failed to load catalogue file '{catalogue_file}': "
              f"{error}")
        sys.exit(1)

    # REQ-1, REQ-3: Load sales record JSON with error handling
    try:
        with open(sales_file, 'r', encoding='utf-8') as file:
            sales_records = json.load(file)
    except (OSError, json.JSONDecodeError) as error:
        print(f"ERROR: Failed to load sales file '{sales_file}': {error}")
        sys.exit(1)

    print(f"Loaded {len(price_catalogue)} products from catalogue")
    print(f"Loaded {len(sales_records)} sales records")

    # REQ-2: Build price lookup and compute sales
    prices = build_price_dict(price_catalogue)
    total_cost = compute_total_sales(sales_records, prices)

    # REQ-7: Calculate elapsed time
    elapsed_time = time.time() - start_time

    # REQ-2, REQ-7: Output results to screen and file
    output_results(total_cost, elapsed_time)


if __name__ == "__main__":
    main()
