# Gold vs US Inflation (CPI)

This project analyzes the relationship between **gold prices** and **U.S. inflation** using reliable macroeconomic data sources.

The goal is to compare **year-over-year (YoY) percentage changes** in gold prices and the U.S. Consumer Price Index (CPI), and to visualize how gold behaves relative to inflation over time.

---

## 📌 Data Sources

- **U.S. Inflation (CPI)**  
  Source: FRED (Federal Reserve Economic Data)  
  Series: `CPIAUCSL`  
  Frequency: Monthly

- **Gold prices**  
  (To be added next step using Yahoo Finance)

---

## ✅ What is implemented so far

- Project structure initialized
- Python virtual environment setup
- Secure handling of API keys using `.env`
- FRED API integration via `fredapi`
- CPI data successfully downloaded from FRED
- `.gitignore` configured to protect secrets and local files

---

## ⏭️ Next steps (planned)

- Integrate gold price data from **Yahoo Finance** (`GC=F` or `GLD`)
- Align gold and CPI data to the same monthly frequency
- Compute **Year-over-Year (% YoY) changes**
- Plot comparison charts (Gold vs Inflation)
- Optional: rolling correlation and regression analysis

---

## 🔐 Environment variables

This project uses environment variables to store sensitive information.

Create a `.env` file in the project root:
