import requests, csv, io, json, os

NSE_URL = 'https://archives.nseindia.com/content/equities/EQUITY_L.csv'
CACHE   = 'nse_cache.json'
_data   = []

def _download():
    try:
        r = requests.get(NSE_URL, headers={'User-Agent': 'Mozilla/5.0'}, timeout=15)
        reader = csv.DictReader(io.StringIO(r.text))
        out = []
        for row in reader:
            if row.get('SERIES','').strip() == 'EQ':
                out.append({
                    'symbol': row['SYMBOL'].strip(),
                    'name':   row['NAME OF COMPANY'].strip()
                })
        with open(CACHE, 'w') as f:
            json.dump(out, f)
        print(f'NSE: downloaded {len(out)} companies')
        return out
    except Exception as e:
        print(f'NSE download failed: {e}')
        return []

def init_nse():
    global _data
    if os.path.exists(CACHE):
        with open(CACHE) as f:
            _data = json.load(f)
        print(f'NSE: {len(_data)} companies loaded from cache')
    else:
        print('NSE: downloading company list...')
        _data = _download()

def refresh_nse():
    global _data
    _data = _download()
    return len(_data)

def search_companies(q, limit=8):
    if len(q) < 2:
        return []
    ql = q.lower()
    starts   = [c for c in _data if c['name'].lower().startswith(ql)]
    contains = [c for c in _data if ql in c['name'].lower() and c not in starts]
    return (starts + contains)[:limit]
