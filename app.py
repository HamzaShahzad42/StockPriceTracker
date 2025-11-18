from flask import Flask, request, jsonify, send_from_directory
import yfinance as yf
import time
import requests
import pandas as pd

app = Flask(__name__)

# --- Caching Setup ---
cache = {}
CACHE_DURATION_SECONDS = 60  # Cache data for 1 minute

@app.route("/search_ticker")
def search_ticker():
    query = request.args.get('query')
    if not query:
        return jsonify({"error": "No query provided"}), 400
    url = f"https://query1.finance.yahoo.com/v1/finance/search?q={query}"
    headers = {'User-Agent': 'Mozilla/5.0'}
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()
        quotes = data.get('quotes', [])
        for quote in quotes:
            if quote.get('quoteType') == 'EQUITY' and 'symbol' in quote:
                return jsonify({
                    "symbol": quote['symbol'],
                    "name": quote.get('shortname', quote['symbol'])
                })
        return jsonify({"error": "No valid stock found for that name."}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/get_stock_data")
def get_stock_data():
    ticker = request.args.get('ticker')
    period = request.args.get('period', '1mo')
    if not ticker:
        return jsonify({"error": "No ticker provided"}), 400

    current_time = time.time()
    cache_key = f"{ticker}_{period}"

    if cache_key in cache and current_time - cache[cache_key]['timestamp'] < CACHE_DURATION_SECONDS:
        return jsonify(cache[cache_key]['data'])

    try:
        stock = yf.Ticker(ticker)
        
        interval_map = {
            "1d": "15m", "5d": "30m", "1mo": "1d", "6mo": "1d",
            "ytd": "1d", "1y": "1d", "max": "1wk"
        }
        interval = interval_map.get(period, '1d')

        hist = stock.history(period=period, interval=interval)
        if hist.empty:
             return jsonify({"error": "No history data found for this ticker/period."}), 404

        info = stock.info

        # --- NEW ROBUST FIX: Safe Data Handling ---
        
        # Helper function to safely get values, replacing NaN/None with 0
        def safe_get(val):
            if val is None or pd.isna(val):
                return 0
            return val

        # Safely get current price and previous close
        current_price = info.get('currentPrice')
        if not current_price or pd.isna(current_price):
            current_price = hist.iloc[-1]['Close']
            
        prev_close = info.get('previousClose')
        
        # 1. Calculate DAILY price change (for the header)
        if safe_get(current_price) > 0 and safe_get(prev_close) > 0:
            daily_price_change = current_price - prev_close
            daily_percent_change = (daily_price_change / prev_close) * 100
        else:
            daily_price_change = 0
            daily_percent_change = 0
            
        # 2. Calculate PERIOD price change (for the chart color)
        start_price = hist.iloc[0]['Close']
        end_price = hist.iloc[-1]['Close']
        
        if safe_get(start_price) > 0 and safe_get(end_price) > 0:
            period_price_change = end_price - start_price
        else:
            period_price_change = 0
        # --- END OF FIX ---

        # Safely get other stats using our helper
        open_price = safe_get(info.get('open'))
        high_price = safe_get(info.get('dayHigh'))
        low_price = safe_get(info.get('dayLow'))
        volume = int(safe_get(info.get('volume'))) # Volume must be int

        if interval in ["15m", "30m"]:
            dates = hist.index.strftime('%Y-%m-%d %H:%M:%S').tolist()
        else:
            dates = hist.index.strftime('%Y-%m-%d').tolist()
            
        # Clean NaN values from price list
        prices = hist['Close'].where(pd.notna(hist['Close']), None).tolist()
        
        response_data = {
            "symbol": ticker.upper(),
            "current_price": round(safe_get(current_price), 2),
            "open": round(open_price, 2),
            "high": round(high_price, 2),
            "low": round(low_price, 2),
            "volume": volume,
            "price_change": round(daily_price_change, 2),
            "percent_change": round(daily_percent_change, 2),
            "period_price_change": round(period_price_change, 2),
            "dates": dates,
            "prices": prices,
            "cached_at": current_time,
            "period_fetched": period
        }
        
        cache[cache_key] = { 'timestamp': current_time, 'data': response_data }
        
        return jsonify(response_data)

    except Exception as e:
        print(f"Error fetching data for {ticker} (period={period}): {e}")
        if 'info' not in locals():
             return jsonify({"error": f"Could not retrieve info for ticker {ticker}. It may be delisted."}), 404
        return jsonify({"error": "Error fetching data. The ticker may be invalid or delisted."}), 500

# --- Static File Routes ---
@app.route("/")
def serve_index():
    return send_from_directory('.', 'index.html')

@app.route("/<path:path>")
def serve_static(path):
    return send_from_directory('.', path)

if __name__ == "__main__":
    app.run(debug=True)
