
import pandas as pd
import sqlite3
from pathlib import Path

project = Path(__file__).resolve().parent.parent

df = pd.read_excel(
    project / "data" / "medical_insurance.csv.xlsx"
)

(project / "database").mkdir(exist_ok=True)

conn = sqlite3.connect(project / "database" / "insurance.db")

df.to_sql("insurance", conn, if_exists="replace", index=False)

count = conn.execute(
    "SELECT COUNT(*) FROM insurance"
).fetchone()[0]

print("Excel records:", len(df))
print("SQLite records:", count)
print("Database created successfully!")

conn.close()
