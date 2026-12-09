import pandas as pd

def find_fvg(df):
    fvgs = []
    for i in range(2, len(df)):
        c1 = df.iloc[i-2]
        c3 = df.iloc[i]
        if c3['low'] > c1['high']:
            fvgs.append({'time': c3['open_time'], 'type': 'BULLISH', 'top': c3['low'], 'bottom': c1['high']})
        elif c1['low'] > c3['high']:
            fvgs.append({'time': c3['open_time'], 'type': 'BEARISH', 'top': c1['low'], 'bottom': c3['high']})
    return pd.DataFrame(fvgs)

def find_order_blocks(df):
    obs = []
    window = 3
    avg_body = abs(df['close'] - df['open']).rolling(window=10).mean()
    for i in range(window, len(df)-window):
        body = abs(df.iloc[i]['close'] - df.iloc[i]['open'])
        if body > (avg_body.iloc[i] * 1.5):
            if df.iloc[i]['close'] > df.iloc[i]['open']: # Bullish move
                if df.iloc[i-1]['close'] < df.iloc[i-1]['open']:
                    obs.append({'time': df.iloc[i-1]['open_time'], 'type': 'BULLISH_OB', 'high': df.iloc[i-1]['high'], 'low': df.iloc[i-1]['low']})
            else: # Bearish move
                if df.iloc[i-1]['close'] > df.iloc[i-1]['open']:
                    obs.append({'time': df.iloc[i-1]['open_time'], 'type': 'BEARISH_OB', 'high': df.iloc[i-1]['high'], 'low': df.iloc[i-1]['low']})
    return pd.DataFrame(obs)