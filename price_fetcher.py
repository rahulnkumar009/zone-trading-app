import yfinance as yf

def fetch_equity_price(symbol):
    try:
        t = yf.Ticker(f'{symbol}.NS')
        h = t.history(period='1d', interval='5m')
        if not h.empty:
            return round(float(h['Close'].iloc[-1]), 2)
    except Exception as e:
        print(f'Price fetch failed for {symbol}: {e}')
    return None
