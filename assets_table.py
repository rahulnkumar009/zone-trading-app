# assets_table.py

def create_assets_table(conn):
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS assets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,

        symbol TEXT UNIQUE,
        name TEXT,
        exchange TEXT,
        type TEXT,

        market_cap REAL,
        industry TEXT,
        sector TEXT,
        sub_sector TEXT,
        year_established INTEGER,

        fii_pct REAL,
        dii_pct REAL,
        promoter_pct REAL,
        public_pct REAL,

        tags TEXT,
        rating TEXT,
        notes TEXT
    )
    """)
    conn.commit()
