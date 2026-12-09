import pandas as pd
import glob
import os

# 1. Saari CSV files dhoondho
files = glob.glob("*.csv")
print(f"Total CSV files mili: {len(files)}")

# 2. BTC aur ETH ki alag list banao
btc_files = [f for f in files if "BTCUSDT" in f]
eth_files = [f for f in files if "ETHUSDT" in f]

def process_and_save(file_list, symbol_name):
    if not file_list:
        print(f"{symbol_name} ke liye koi file nahi mili.")
        return
        
    dfs = []
    for f in file_list:
        # Header nahi hota, aur agar koi khali line ho toh skip karo
        df = pd.read_csv(f, header=None, on_bad_lines='skip')
        
        if df.shape[1] >= 12:
            df = df.iloc[:, :12] 
            df.columns = ['open_time','open','high','low','close','volume',
                          'close_time','quote_volume','trades',
                          'taker_buy_base','taker_buy_quote','ignore']
            
            # Numeric values ko force karo, warna string reh jayengi
            df['open_time'] = pd.to_numeric(df['open_time'], errors='coerce')
            
            # Sirf zaruri columns rakho aur drop NaN
            df = df[['open_time', 'open', 'high', 'low', 'close', 'volume']]
            df = df.dropna(subset=['open_time']) 
            dfs.append(df)
    
    if dfs:
        merged = pd.concat(dfs, ignore_index=True)
        
        # Duplicates hatao aur sort karo
        merged = merged.drop_duplicates(subset=['open_time']).sort_values('open_time').reset_index(drop=True)
        
        # 🔥 YAHAN FIX HAI 🔥
        # errors='coerce' lagaya hai taaki kharab dates skip ho jayein (NaT ban jayein)
        merged['open_time'] = pd.to_datetime(merged['open_time'], unit='ms', errors='coerce')
        
        # Jin lines ki date convert nahi hui, unhe hata do
        merged = merged.dropna(subset=['open_time'])
        
        output_name = f"{symbol_name}_clean.csv"
        merged.to_csv(output_name, index=False)
        print(f"✅ {symbol_name} ki {len(dfs)} files merge ho gayi. Total rows: {len(merged)}")
        print(f"Saved as: {output_name}")

# Run the function for both
print("--- BTC Data Process kar rahe hain ---")
process_and_save(btc_files, "BTCUSDT")

print("\n--- ETH Data Process kar rahe hain ---")
process_and_save(eth_files, "ETHUSDT")