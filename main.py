# This script compares YoY inflation(%) vs YoY gold change(%) 

import os
import pandas as pd
import matplotlib.pyplot as plt
from fredapi import Fred
from dotenv import load_dotenv
import yfinance as yf

#  --- FRED API KEY --- Remove later for key security
load_dotenv()
api_key = os.getenv("FRED_API_KEY")

if not api_key:
    raise RuntimeError("Fred api key didnt found in .env")

fred = Fred(api_key=api_key)

# ---Download data ---
# CPI from FRED (Monthly)
cpi = fred.get_series('CPIAUCSL') # CPI
cpi = cpi.to_frame("CPI")
cpi.index = pd.to_datetime(cpi.index)
cpi = cpi.resample("ME").last()

# Gold From yahoo finance
# Choose one
#   "GC=F" -> COMEX Gold Futures (Commob proxy for spot)
#   "GLD" -> Gold ETF

GOLD_TICKER = "GC=F" # or "GLD"
START_DATE = "2000-01-01"

raw = yf.download(GOLD_TICKER, start=START_DATE,progress=False)

if raw.empty:
    raise RuntimeError(f"Yahoo download returned empty data for {GOLD_TICKER}.")

# Normalize columns to a flat index and extract a signle price series
if isinstance(raw.columns, pd.MultiIndex):
    # Prefer Adj Close then Close
    if ("Adj Close", GOLD_TICKER) in raw.columns:
        s = raw[("Adj Close", GOLD_TICKER)]
    elif ("Close", GOLD_TICKER) in raw.columns:
        s = raw[("Close", GOLD_TICKER)]
    else:
        # Fallback to first column avaliable
        s = raw.iloc[:,0]
else: 
    price_col = "Adj Close" if "Adj Close" in raw.columns else "Close"
    s = raw[price_col]

gold = s.to_frame(name="GOLD")
gold.index = pd.to_datetime(gold.index)
    

# Daily -> Monthly average
gold = gold.resample("ME").mean()
# Merge CPI and GOLD
df = pd.concat([cpi,gold], axis=1).dropna()
# --- Year-over-Year % change ---
df["infl_yoy_pct"] = df["CPI"].pct_change(12) * 100
df["gold_yoy_pct"] = df["GOLD"].pct_change(12) * 100

# --- Plot YoY comparison ---
plt.figure()
plt.plot(df.index, df["infl_yoy_pct"], label="US Inflation (YoY %)")
plt.plot(df.index, df["gold_yoy_pct"], label="Gold (YoY %)")
plt.title("US Inflation vs Gold (YoY % Change)")
plt.xlabel("Date")
plt.ylabel("Percent")
plt.legend()
plt.grid(True)
plt.show()



# Indexed LEVELS (start = 100)

df2 = df[["CPI", "GOLD"]].copy()
df2 = df2.dropna()
df2["CPI_index"] = (df2["CPI"] / df2["CPI"].iloc[0]) * 100
df2["GOLD_index"] = (df2["GOLD"] / df2["GOLD"].iloc[0]) * 100

plt.figure()
plt.plot(df2.index, df2["CPI_index"], label = "CPI (Indexed)")
plt.plot(df2.index, df2["GOLD_index"], label = "GOLD (Indexed)")
plt.title("Indexed Levels (start=100): CPI vs GOLD")
plt.xlabel("Date")
plt.ylabel("Index")
plt.legend()
plt.grid(True)
plt.show()



