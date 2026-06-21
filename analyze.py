import duckdb

con = duckdb.connect("products.db")

result = con.execute("SELECT category, AVG(price) " \
"FROM products GROUP BY category").fetchall()

with open("price_report.md", "w") as file:
    file.write("# Average Price by Category\n\n")
    for category, avg_price in result:
        file.write(f"{category}: ${avg_price:.2f}\n")