from datetime import datetime
import logging

def is_valid_april_2024(date_str):
    try:
        date = datetime.strptime(date_str, "%Y-%m-%d")
        return date.year == 2024 and date.month == 4
    except:
        logging.warning(f"Invalid date: {date_str}")
        return False


def aggregate_sales(sales, inventory):
    aggregated = {}
    valid_transactions = 0

    for sale in sales:
        pid = sale['product_id']
        qty = int(sale['quantity_sold'])

        if not is_valid_april_2024(sale['transaction_date']):
            continue

        if qty < 0:
            logging.warning(f"Negative quantity: {qty}")
            continue

        if pid not in inventory:
            logging.warning(f"Unknown product ID: {pid}")
            continue

        aggregated[pid] = aggregated.get(pid, 0) + qty
        valid_transactions += 1

    return aggregated, valid_transactions