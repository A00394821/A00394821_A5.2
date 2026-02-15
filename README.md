
# A00394821_A5.2

## Note on Filename

The filename `computeSales.py` violates PEP 8 naming convention (should be `compute_sales.py`). Per assignment Req 4, the exact name `computeSales.py` is required. The file includes `# pylint: disable=invalid-name` to suppress this warning and maintain a 10.00/10 score.


## Running Tests

All test cases use `TC1.ProductList.json` as the price catalogue.

### TC1 — Clean Data (Expected: $2,481.86)

```bash
python computeSales.py TC1.ProductList.json TC1.Sales.json
```

### TC2 — Large Quantities & Negatives (Expected: $166,568.23)

```bash
python computeSales.py TC1.ProductList.json TC2.Sales.json
```

### TC3 — Invalid Products (Expected: $165,235.37)

```bash
python computeSales.py TC1.ProductList.json TC3.Sales.json
```

## Linting

```bash
flake8 computeSales.py
pylint computeSales.py
```


