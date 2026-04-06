def calculate_inventory(inventory, sales_data):
    results = []

    for pid, details in inventory.items():
        total_sold = sales_data.get(pid, 0)
        final_stock = details['current_stock'] - total_sold

        stock_error = False
        if final_stock < 0:
            final_stock = 0
            stock_error = True

        if final_stock == 0:
            status = "OUT_OF_STOCK"
        elif final_stock <= 10:
            status = "LOW_STOCK"
        else:
            status = "AVAILABLE"

        results.append({
            "product_id": pid,
            "product_name": details["product_name"],
            "category": details["category"],
            "current_stock": details["current_stock"],
            "total_sold_quantity": total_sold,
            "final_stock": final_stock,
            "stock_status": status,
            "total_sales_value": total_sold * details["unit_price"],
        })

    return results