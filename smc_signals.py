import pandas as pd
from smc_patterns import find_fvg, find_order_blocks

def analyze_market(symbol):
    filename = f"{symbol}_clean.csv"
    print(f"\n=====================================")
    print(f" {symbol} Full SMC Analysis (FVG & OB)")
    print(f"=====================================")
    
    try:
        df = pd.read_csv(filename)
        df['open_time'] = pd.to_datetime(df['open_time'])
        
        # Last 50 candles ka data
        recent_df = df.tail(50).copy().reset_index(drop=True)
        
        # 1. FVG
        print("\n--- Fair Value Gaps (FVG) ---")
        fvgs = find_fvg(recent_df)
        if fvgs.empty:
            print("Koi FVG nahi mila recent data mein.")
        else:
            for index, row in fvgs.iterrows():
                time_str = row['time'].strftime('%Y-%m-%d %H:%M')
                print(f"[{time_str}] {row['type']} FVG | Top: {row['top']} | Bottom: {row['bottom']}")
                
        # 2. Order Blocks
        print("\n--- Order Blocks (OB) ---")
        obs = find_order_blocks(recent_df)
        if obs.empty:
            print("Koi Order Block nahi mila.")
        else:
            for index, row in obs.iterrows():
                time_str = row['time'].strftime('%Y-%m-%d %H:%M')
                print(f"[{time_str}] {row['type']} | High: {row['high']} | Low: {row['low']}")

    except FileNotFoundError:
        print(f"❌ Error: {filename} nahi mili.")

# Run for BTC
analyze_market("BTCUSDT")