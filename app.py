from flask import Flask, request, jsonify, render_template
from database import init_db, _conn
import yfinance as yf

app = Flask(__name__)
init_db()

# -------------------- ROUTES --------------------

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/assets')
def assets_page():
    return render_template('assets.html')


# -------------------- ASSETS APIs --------------------

@app.route('/api/assets', methods=['GET'])
def get_assets():
    with _conn() as c:
        rows = c.execute("SELECT * FROM assets ORDER BY name").fetchall()
    return jsonify([dict(r) for r in rows])


@app.route('/api/assets', methods=['POST'])
def add_asset():
    data = request.json

    if not data.get('name'):
        return jsonify({'error': 'Asset name required'}), 400

    with _conn() as c:
        c.execute(
            """INSERT INTO assets 
            (symbol, name, exchange, type, sector, market_cap, current_price, fii_pct, dii_pct, promoter_pct, public_pct, rating, tags, notes) 
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (
                data.get('symbol'),
                data.get('name'),
                data.get('exchange'),
                data.get('type'),
                data.get('sector'),
                data.get('market_cap'),
                data.get('current_price'),
                data.get('fii_pct'),
                data.get('dii_pct'),
                data.get('promoter_pct'),
                data.get('public_pct'),
                data.get('rating'),
                data.get('tags'),
                data.get('notes')
            )
        )

    return jsonify({'status': 'created'})


@app.route('/api/assets/<int:aid>', methods=['PUT'])
def update_asset(aid):
    data = request.json

    with _conn() as c:
        c.execute(
            """UPDATE assets SET 
            name=?, exchange=?, type=?, market_cap=?, sector=?, 
            fii_pct=?, dii_pct=?, promoter_pct=?, public_pct=?, 
            rating=?, tags=?, notes=?, current_price=? 
            WHERE id=?""",
            (
                data.get('name'),
                data.get('exchange'),
                data.get('type'),
                data.get('market_cap'),
                data.get('sector'),
                data.get('fii_pct'),
                data.get('dii_pct'),
                data.get('promoter_pct'),
                data.get('public_pct'),
                data.get('rating'),
                data.get('tags'),
                data.get('notes'),
                data.get('current_price'),
                aid
            )
        )

    return jsonify({'status': 'updated'})


@app.route('/api/assets/<int:aid>', methods=['DELETE'])
def delete_asset(aid):
    with _conn() as c:
        c.execute("DELETE FROM assets WHERE id=?", (aid,))
    return jsonify({'status': 'deleted'})


# -------------------- ZONES APIs --------------------

@app.route('/api/zones', methods=['GET'])
def get_zones():
    with _conn() as c:
        rows = c.execute("SELECT * FROM zones ORDER BY id DESC").fetchall()
    return jsonify([dict(r) for r in rows])


@app.route('/api/zones', methods=['POST'])
def add_zone():
    data = request.json

    if not data.get('company_name'):
        return jsonify({'error': 'Company name required'}), 400

    # CLEAN DATA
    for k, v in data.items():
        if v == '' or v == 'nan':
            data[k] = None

    with _conn() as c:
        c.execute(
            """INSERT INTO zones 
            (company_name, symbol, entry_price, sl_price, target_price, duration, zone_type, datr, capital, formation_date, status, remarks) 
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""",
            (
                data.get('company_name'),
                data.get('symbol'),
                data.get('entry_price'),
                data.get('sl_price'),
                data.get('target_price'),
                data.get('duration'),
                data.get('zone_type'),
                float(data.get('datr') or 0),
                float(data.get('capital') or 0),
                data.get('formation_date'),
                data.get('status'),
                data.get('remarks')
            )
        )

    return jsonify({'status': 'created'})


@app.route('/api/zones/<int:zid>', methods=['PUT'])
def update_zone(zid):
    data = request.json

    if not data.get('company_name'):
        return jsonify({'error': 'Company name required'}), 400

    # CLEAN DATA
    for k, v in data.items():
        if v == '' or v == 'nan':
            data[k] = None

    with _conn() as c:
        c.execute(
            """UPDATE zones SET 
            company_name=?, symbol=?, entry_price=?, sl_price=?, 
            target_price=?, duration=?, zone_type=?, datr=?, capital=?, formation_date=?, status=?, remarks=? 
            WHERE id=?""",
            (
                data.get('company_name'),
                data.get('symbol'),
                data.get('entry_price'),
                data.get('sl_price'),
                data.get('target_price'),
                data.get('duration'),
                data.get('zone_type'),
                float(data.get('datr') or 0),
                float(data.get('capital') or 0),
                data.get('formation_date'),
                data.get('status'),
                data.get('remarks'),
                zid
            )
        )

    return jsonify({'status': 'updated'})


@app.route('/api/zones/<int:zid>', methods=['DELETE'])
def delete_zone(zid):
    with _conn() as c:
        c.execute("DELETE FROM zones WHERE id=?", (zid,))
    return jsonify({'status': 'deleted'})


# -------------------- PRICE FETCH --------------------

def fetch_price(symbol):
    try:
        t = yf.Ticker(f"{symbol}.NS")
        h = t.history(period='1d')
        if not h.empty:
            return round(float(h['Close'].iloc[-1]), 2)
    except Exception as e:
        print("ERROR fetching:", symbol, e)
    return None


@app.route('/api/refresh-prices', methods=['POST'])
def refresh_prices():
    try:
        with _conn() as c:
            rows = c.execute("SELECT id, symbol, type FROM assets").fetchall()

            for r in rows:
                if r['type'] == 'Stock':
                    price = fetch_price(r['symbol'])

                    if price is not None:
                        c.execute(
                            "UPDATE assets SET current_price=? WHERE id=?",
                            (price, r['id'])
                        )
                        print(f"{r['symbol']} updated → {price}")

        return jsonify({'status': 'updated'})

    except Exception as e:
        print("REFRESH ERROR:", e)
        return jsonify({'status': 'safe-fail'})


# -------------------- RUN --------------------

if __name__ == '__main__':
    app.run(debug=True, port=5050)