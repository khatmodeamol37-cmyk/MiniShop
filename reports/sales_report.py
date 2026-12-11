
import sqlite3
import pandas as pd
from pathlib import Path

# Locate the existing SQLite database
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "backend" / "minishop.db"

# Connect to the database
connection = sqlite3.connect(DB_PATH)

try:
    # Read orders and order items into a DataFrame
    query = """
        SELECT
            o.id AS order_id,
            o.status,
            o.created_at,
            oi.product_id,
            p.name AS product_name,
            oi.quantity,
            oi.price,
            (oi.quantity * oi.price) AS item_total
        FROM orders o
        JOIN order_items oi ON o.id = oi.order_id
        JOIN products p ON oi.product_id = p.id
        ORDER BY o.id
    """

    df = pd.read_sql_query(query, connection)

    if df.empty:
        print("No order data found. Create an order first.")
    else:
        # Only count completed orders as sales
        completed_orders = df[
            df["status"].str.lower() == "completed"
        ].copy()

        total_revenue = completed_orders["item_total"].sum()

        print("\nSales Report")
        print("-" * 40)
        print("Completed order revenue:", round(total_revenue, 2))

        # Calculate revenue by product
        product_report = (
            completed_orders.groupby("product_name", as_index=False)
            .agg(
                units_sold=("quantity", "sum"),
                revenue=("item_total", "sum")
            )
        )

        print("\nProduct-wise Sales:")
        print(product_report)

        # Export the detailed sales data
        output_path = BASE_DIR / "reports" / "sales_report.csv"
        df.to_csv(output_path, index=False)

        print("\nCSV report saved to:", output_path)

finally:
    connection.close()
