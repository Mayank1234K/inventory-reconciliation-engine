import csv
import json

def write_inventory_report(data, path):
    keys = [
        "product_id", "product_name", "category",
        "current_stock", "total_sold_quantity",
        "final_stock", "stock_status", "total_sales_value"
    ]

    with open(path, 'w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=keys)
        writer.writeheader()
        writer.writerows(data)


def write_summary(data, total_transactions, path):
    total_sales = sum(d['total_sales_value'] for d in data)
    low_stock = sum(1 for d in data if d['stock_status'] == "LOW_STOCK")
    out_stock = sum(1 for d in data if d['stock_status'] == "OUT_OF_STOCK")

    summary = {
        "total_products": len(data),
        "total_transactions_processed": total_transactions,
        "total_sales_value": total_sales,
        "low_stock_products": low_stock,
        "out_of_stock_products": out_stock
    }

    with open(path, 'w') as f:
        json.dump(summary, f, indent=4)