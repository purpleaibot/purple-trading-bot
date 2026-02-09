import ccxt
import pandas as pd
import os

# PROJECT ID: vet_data_001
# Purpose: Pull 200 candles of VET/USDT 4H data for Alex to inspect.

def fetch_vet_data():
    try:
        exchange = ccxt.binance({'enableRateLimit': True})
        symbol = 'VET/USDT'
        timeframe = '4h'
        limit = 200
        
        print(f"📡 Harvesting {limit} candles for {symbol} on {timeframe}...")
        
        ohlcv = exchange.fetch_ohlcv(symbol, timeframe=timeframe, limit=limit)
        
        df = pd.DataFrame(ohlcv, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
        df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
        
        # Check for uniqueness as requested earlier
        unique_count = df['timestamp'].nunique()
        
        # Save to project data folder
        os.makedirs('projects/binance-tracker/data', exist_ok=True)
        csv_path = 'projects/binance-tracker/data/vet_4h.csv'
        df.to_csv(csv_path, index=False)
        
        report = [
            f"✅ Success: {len(df)} candles retrieved.",
            f"💎 Uniqueness: {unique_count}/{len(df)} unique timestamps.",
            f"📍 First Candle: {df['timestamp'].iloc[0]}",
            f"📍 Last Candle: {df['timestamp'].iloc[-1]}",
            f"📊 Last Close: ${df['close'].iloc[-1]:.6f}",
            f"📁 Saved to: {csv_path}"
        ]
        
        return "\n".join(report)
        
    except Exception as e:
        return f"❌ Error: {str(e)}"

if __name__ == "__main__":
    print(fetch_vet_data())
