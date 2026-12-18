import yfinance as yf

df = yf.download("^NSEI", start="2024-01-01", progress=False)
print(df.tail())
print("Setup working!")


