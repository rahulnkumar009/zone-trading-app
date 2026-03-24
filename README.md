# 🎯 Trading Zone Tracker

A local web app for tracking demand/supply zones with live equity prices and sound alerts.

---

## First-Time Setup

### 1. Install Python 3
Download from https://python.org if not already installed.

### 2. Open Terminal
On Mac: Cmd+Space → type "Terminal" → Enter

### 3. Navigate to app folder
```bash
cd /path/to/trading_app
```

### 4. Make start script executable (one time only)
```bash
chmod +x start.sh
```

### 5. Start the app
```bash
./start.sh
```
Or directly:
```bash
python3 app.py
```

### 6. Open in browser
http://localhost:5050

Keep the Terminal window open while using the app.

---

## Daily Usage

1. Run `./start.sh` in Terminal
2. Open http://localhost:5050 in Chrome/Safari
3. Update commodity prices each morning (top panel)
4. Add zones as you find them on TradingView
5. Sort by Alert column — "Coming Today" zones are at the top
6. Sound alert fires when any zone hits "Coming Today"

---

## Alert Logic (same as your Excel)
- `|Current Price - Entry| / DATR < 1` → **Coming Today** 🔴
- `< 2` → **Coming Tomorrow** 🟠  
- `<= 5` → **Current Week** 🟡
- `> 5` → **Next Week**
- Zone not matured yet → **Not Ready** (no alert)

## R:R Calculation
- Demand (DZ, PD, GU): `(Target - Entry) / (Entry - SL)`
- Supply (SZ, PS, GD): `(Entry - Target) / (SL - Entry)`

---

## NSE Symbol List
Downloaded automatically on first run from NSE's public list.
To refresh the company list: there's a refresh option in the app.

## Price Refresh
- Equity prices auto-fetch every 5 minutes via Yahoo Finance (~15 min delay)
- Use ⟳ Refresh button for immediate update
- Commodity prices: manual input each morning

---

## Data Storage
All zones stored in `trading.db` (SQLite) in the app folder.
Your data persists across restarts.
