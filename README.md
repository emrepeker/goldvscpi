# Gold vs US Inflation (CPI)

This project compares **U.S. inflation** (CPI) with **gold price changes** using:

- **FRED** for CPI data
- **Yahoo Finance** for gold prices (e.g., `GC=F` or `GLD`)

The main focus is on:

- **Year-over-Year (YoY) % change** comparison
- **Indexed levels (start=100)** to compare long-run growth paths

---

## ✅ Current status

### Implemented

- Secure API key handling via `.env` (not committed)
- CPI download from FRED using `fredapi`
- Gold price download from Yahoo Finance using `yfinance`
- Monthly alignment
- Two charts:
  1. CPI YoY % vs Gold YoY %
  2. Indexed levels (start=100): CPI vs Gold

### In progress / Next steps

- Rolling correlation (e.g., 5y/10y window)
- Real gold series (deflated by CPI): `GOLD / CPI`
- Optional regression analysis (inflation vs gold)

---

## 📌 Data sources

### Inflation (CPI)

- Source: FRED (Federal Reserve Economic Data)
- Series: `CPIAUCSL` (monthly)

### Gold

- Source: Yahoo Finance
- Default ticker: `GC=F` (COMEX Gold Futures)
- Alternative ticker: `GLD` (Gold ETF)

---

## 🔐 Environment variables

Create a `.env` file in the project root:
