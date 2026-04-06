# Inventory Reconciliation & Sales Analysis Engine
 User story 9 with all requirements
## Overview
This project processes inventory and sales data to reconcile stock levels and generate reports.

## Features
- Sales filtering (April 2024 only)
- Inventory reconciliation
- Stock status classification
- Error handling & logging
- CSV & JSON reporting
- Unit testing (80%+ coverage)

## How to Run
python src/main.py

## Run Tests
python -m unittest discover tests

## Assumptions
- Dates are in YYYY-MM-DD format
- Negative sales ignored
- Unknown products logged

## Edge Cases Handled
- Invalid dates
- Missing product IDs
- Negative stock → reset to 0