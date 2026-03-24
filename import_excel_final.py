import pandas as pd
import sqlite3

# Load Excel
df = pd.read_excel("Test Zones.xlsx")

# Connect DB
conn = sqlite3.connect("trading.db")
cursor = conn.cursor()

for _, row in df.iterrows():

    company = str(row.get("Equity (Company Name)", "") or row.get("Equity", "")).strip()
    if not company:
        continue

    cursor.execute("""
    INSERT INTO zones (
        company_name,
        sector,
        zone_type,
        zone_status,
        remarks,
        duration,
        formation_date,
        only_good_after,
        entry_price,
        sl_price,
        target_price,
        datr,
        qty,
        capital,
        current_price
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        company,
        str(row.get("Sector", "")),
        str(row.get("Zone Type (DZ/ SZ etc)", "")),
        str(row.get("Zone Status", "")),
        str(row.get("Remarks", "")),
        str(row.get("Duration", "")),
        str(row.get("Zone Formation Date", "")),
        str(row.get("Only Good After (Zone Maturity Date)", "")),
        float(row.get("Entry", 0)),
        float(row.get("Stop Loss", 0)),
        float(row.get("Target", 0)),
        float(row.get("DATR", 0)),
        int(row.get("QTY", 0)),
        float(row.get("Capital (help calculate qty)", 10000)),
        float(row.get("Current Price", 0))
    ))

conn.commit()
conn.close()

print("Import done")
