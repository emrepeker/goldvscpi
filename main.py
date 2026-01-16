# This script compares YoY inflation(%) vs YoY gold change(%) 

import os
import pandas as pd
import matplotlib.pyplot as plt
from fredapi import Fred
from dotenv import load_dotenv


#  --- FRED API KEY --- Remove later for key security
load_dotenv()
api_key = os.getenv("FRED_API_KEY")
fred = Fred(api_key=api_key)
results = fred.search('NASDAQQGLDI')
print (results)
# ---Download data ---
cpi = fred.get_series('CPIAUCSL') # CPI
gold = fred.get_series("NASDAQQGLDI") # Gold (London AM fix)

# --- Convert to DateFrame ---
df = pd.DataFrame({
    "CPI" : cpi,
    "GOLD" : gold
})

# --- Monthly aligment ---
df = df.resample("M").mean().dropna()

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







 




