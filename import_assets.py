import pandas as pd
import sqlite3

DB = 'trading.db'
EXCEL_FILE = 'asset_import_template.xlsx'

conn = sqlite3.connect(DB)
df = pd.read_excel(EXCEL_FILE)

df.columns = [c.strip().lower() for c in df.columns]

cursor = conn.cursor()

for _, row in df.iterrows():
    cursor.execute("""
    INSERT OR IGNORE INTO assets
    (symbol, name, exchange, type, market_cap, industry, sector,
     sub_sector, year_established, fii_pct, dii_pct,
     promoter_pct, public_pct, tags, rating, notes)
    VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
    """, (
        row.get('symbol'),
        row.get('name'),
        row.get('exchange'),
        row.get('type'),
        row.get('market_cap'),
        row.get('industry'),
        row.get('sector'),
        row.get('sub_sector'),
        row.get('year_established'),
        row.get('fii_pct'),
        row.get('dii_pct'),
        row.get('promoter_pct'),
        row.get('public_pct'),
        row.get('tags'),
        row.get('rating'),
        row.get('notes')
    ))

conn.commit()
conn.close()

print("Import completed successfully!")
