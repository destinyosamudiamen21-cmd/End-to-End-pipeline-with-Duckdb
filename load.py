import duckdb
import json
import pandas as pd

with open("product_data.json", "r") as file:
    data = json.load(file)

con = duckdb.connect("products.db")

df = pd.DataFrame(data)

con.execute("CREATE OR REPLACE TABLE products AS SELECT * FROM df")

