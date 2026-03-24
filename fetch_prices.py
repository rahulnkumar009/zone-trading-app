import yfinance as yf
from database import _conn

def fetch_equity_price(symbol):
    try:
        t = yf.Ticker(f'{symbol}.NS')
        h = t.history(period='1d', interval='5m')
        if not h.empty:
            return round(float(h['Close'].iloc[-1]), 2)
    except Exception as e:
        print(f'Price fetch failed for {symbol}: {e}')
    return None

def update_all_prices():
    with _conn() as c:
        rows = c.execute("SELECT id, symbol, type FROM assets").fetchall()

        for r in rows:
            if r['type'] == 'Stock':
                price = fetch_equity_price(r['symbol'])
                if price:
                    c.execute("UPDATE assets SET current_price=? WHERE id=?", (price, r['id']))
                    print(f"{r['symbol']} -> {price}")

if __name__ == "__main__":
    update_all_prices()
    print("Done updating prices.")
