from features.technical_indicators import compute_rsi, compute_macd

df["RSI"] = compute_rsi(df)
df["MACD"], df["MACD_Signal"] = compute_macd(df)

df.dropna(inplace=True)
