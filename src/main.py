import logging
from src.loader import load_inventory, load_sales
from src.sales_aggregator import aggregate_sales
from src.inventory_engine import calculate_inventory
from src.reporter import write_inventory_report, write_summary

logging.basicConfig(filename="logs/inventory.log", level=logging.INFO)

def main():
    inventory = load_inventory("data/inventory.csv")
    sales = load_sales("data/sales_transactions.csv")

    aggregated_sales, valid_tx = aggregate_sales(sales, inventory)

    final_data = calculate_inventory(inventory, aggregated_sales)

    write_inventory_report(final_data, "inventory_reconciliation.csv")
    write_summary(final_data, valid_tx, "sales_summary.json")

    print("Processing completed successfully!")

if __name__ == "__main__":
    main()