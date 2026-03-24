import sqlite3
from datetime import datetime

DB = 'trading.db'

def _conn():
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    return c

DEFAULT_SETTINGS = {
    # Equity buffer % of DATR by duration
    'buf_eq_W':      10.0,
    'buf_eq_D':       2.0,
    'buf_eq_4H':     10.0,
    'buf_eq_3H':     10.0,
    'buf_eq_2H':      5.0,
    'buf_eq_1H':     10.0,
    'buf_eq_125Min': 10.0,
    'buf_eq_75Min':   0.2,
    'buf_eq_45Min':   0.2,
    'buf_eq_30Min':   0.2,
    'buf_eq_25Min':   0.2,
    'buf_eq_15Min':   0.2,
    'buf_eq_10Min':   0.2,
    'buf_eq_5Min':    0.2,
    'buf_eq_3Min':    0.2,
    'buf_eq_1Min':    0.2,
    # Commodity buffer % of DATR by duration
    'buf_co_W':      30.0,
    'buf_co_D':      20.0,
    'buf_co_4H':     25.0,
    'buf_co_3H':     20.0,
    'buf_co_2H':     15.0,
    'buf_co_1H':     10.0,
    'buf_co_125Min': 10.0,
    'buf_co_75Min':  10.0,
    'buf_co_45Min':  10.0,
    'buf_co_30Min':  10.0,
    'buf_co_25Min':  10.0,
    'buf_co_15Min':  10.0,
    'buf_co_10Min':  10.0,
    'buf_co_5Min':   10.0,
    'buf_co_3Min':   10.0,
    'buf_co_1Min':   10.0,
    # Position sizing
    'position_size_pct': 0.5,
    # Alert proximity (multiples of DATR)
    'alert_today':    1.0,
    'alert_tomorrow': 2.0,
    'alert_week':     5.0,
}

def init_db():
    with _conn() as c:
        # ASSETS TABLE (NEW)
        c.execute('''CREATE TABLE IF NOT EXISTS assets (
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
        )''')
        c.execute('''CREATE TABLE IF NOT EXISTS zones (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            company_name    TEXT,
            symbol          TEXT,
            sector          TEXT,
            zone_type       TEXT,
            zone_status     TEXT,
            remarks         TEXT,
            duration        TEXT,
            formation_date  TEXT,
            only_good_after TEXT,
            entry_price     REAL,
            sl_price        REAL,
            target_price    REAL,
            datr            REAL,
            qty             INTEGER,
            capital         REAL DEFAULT 10000,
            is_commodity    INTEGER DEFAULT 0,
            commodity_name  TEXT,
            current_price   REAL,
            last_updated    TEXT,
            created_at      TEXT DEFAULT CURRENT_TIMESTAMP
        )''')
        c.execute('''CREATE TABLE IF NOT EXISTS commodity_prices (
            name       TEXT PRIMARY KEY,
            price      REAL DEFAULT 0,
            updated_at TEXT
        )''')
        for name in ['Crude', 'Natural Gas', 'Aluminium', 'Zinc', 'Copper']:
            c.execute('INSERT OR IGNORE INTO commodity_prices VALUES (?,0,?)',
                      (name, datetime.now().isoformat()))
        c.execute('''CREATE TABLE IF NOT EXISTS settings (
            key   TEXT PRIMARY KEY,
            value REAL
        )''')
        for k, v in DEFAULT_SETTINGS.items():
            c.execute('INSERT OR IGNORE INTO settings VALUES (?,?)', (k, v))

def get_settings():
    with _conn() as c:
        rows = c.execute('SELECT key,value FROM settings').fetchall()
    s = {r['key']: r['value'] for r in rows}
    # fill any missing keys with defaults
    for k, v in DEFAULT_SETTINGS.items():
        if k not in s:
            s[k] = v
    return s

def save_settings(d):
    with _conn() as c:
        for k, v in d.items():
            c.execute('INSERT OR REPLACE INTO settings VALUES (?,?)', (k, float(v)))

def get_all_zones():
    with _conn() as c:
        rows = c.execute('SELECT * FROM zones ORDER BY id DESC').fetchall()
    return [dict(r) for r in rows]

def add_zone(d):
    with _conn() as c:
        c.execute('''INSERT INTO zones
            (company_name,symbol,sector,zone_type,zone_status,remarks,duration,
             formation_date,only_good_after,entry_price,sl_price,target_price,
             datr,qty,capital,is_commodity,commodity_name)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)''',
            (d.get('company_name'), d.get('symbol'), d.get('sector'),
             d.get('zone_type'), d.get('zone_status'), d.get('remarks',''),
             d.get('duration'), d.get('formation_date'), d.get('only_good_after'),
             d.get('entry_price'), d.get('sl_price'), d.get('target_price'),
             d.get('datr'), d.get('qty'), d.get('capital', 10000),
             d.get('is_commodity', 0), d.get('commodity_name','')))

def update_zone(zid, d):
    with _conn() as c:
        c.execute('''UPDATE zones SET
            company_name=?,symbol=?,sector=?,zone_type=?,zone_status=?,remarks=?,
            duration=?,formation_date=?,only_good_after=?,entry_price=?,sl_price=?,
            target_price=?,datr=?,qty=?,capital=?,is_commodity=?,commodity_name=?
            WHERE id=?''',
            (d.get('company_name'), d.get('symbol'), d.get('sector'),
             d.get('zone_type'), d.get('zone_status'), d.get('remarks',''),
             d.get('duration'), d.get('formation_date'), d.get('only_good_after'),
             d.get('entry_price'), d.get('sl_price'), d.get('target_price'),
             d.get('datr'), d.get('qty'), d.get('capital', 10000),
             d.get('is_commodity', 0), d.get('commodity_name',''), zid))

def delete_zone(zid):
    with _conn() as c:
        c.execute('DELETE FROM zones WHERE id=?', (zid,))

def update_zone_price(zid, price):
    with _conn() as c:
        c.execute('UPDATE zones SET current_price=?,last_updated=? WHERE id=?',
                  (price, datetime.now().strftime('%H:%M:%S'), zid))

def get_commodity_prices():
    with _conn() as c:
        rows = c.execute('SELECT name,price FROM commodity_prices').fetchall()
    return {r['name']: r['price'] for r in rows}

def set_commodity_price(name, price):
    with _conn() as c:
        c.execute('UPDATE commodity_prices SET price=?,updated_at=? WHERE name=?',
                  (price, datetime.now().isoformat(), name))
