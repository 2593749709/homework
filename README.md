# An Interactive Stock Performance Dashboard: A Python-Based Analytical Tool for Retail Investors

## Abstract

This project presents an interactive stock analysis dashboard developed using Python and Streamlit, designed to facilitate rapid assessment of equity performance, risk characteristics, and technical indicators. The tool integrates both local CSV data processing and live Yahoo Finance API connectivity, providing users with a flexible analytical environment. Through visualisations including candlestick charts, moving average overlays, and statistical summaries, the dashboard enables users to derive actionable insights from historical financial data without requiring programming expertise.

## 1. Problem Definition and Intended Audience

### 1.1 Analytical Problem

Individual investors and finance students often face barriers when attempting to conduct quantitative stock analysis. Traditional financial platforms provide extensive data but frequently lack intuitive, customisable analytical interfaces. This project addresses the following research question:

> *How can an interactive dashboard facilitate efficient exploratory data analysis of equity performance metrics for non-specialist users?*

### 1.2 Target Audience

The primary intended users are:
- **Retail investors** seeking to evaluate stock performance before making investment decisions
- **Finance students** requiring a pedagogical tool for understanding technical indicators and risk metrics
- **Early-career analysts** who benefit from rapid data exploration prior to deeper quantitative modelling

## 2. Data Description

### 2.1 Data Source

All financial data employed in this project are obtained from **Yahoo Finance**, a widely cited open-access repository of historical market data. Data were accessed via two complementary methods:

| Method | Description | Use Case |
|--------|-------------|----------|
| Yahoo Finance Web Interface | Manual CSV download | Stable offline analysis |
| `yfinance` Python Library | Programmatic API retrieval | Real-time data updates |

**Access Date:** 19 April 2026

### 2.2 Data Structure

Each dataset comprises daily OHLCV (Open, High, Low, Close, Volume) records. The following table summarises the key fields:

| Field | Type | Description |
|-------|------|-------------|
| `Date` | DateTime | Trading day identifier |
| `Open` | Float | Opening price (USD) |
| `High` | Float | Intraday maximum price (USD) |
| `Low` | Float | Intraday minimum price (USD) |
| `Close` | Float | Closing price (USD) |
| `Adj Close` | Float | Adjusted closing price accounting for corporate actions |
| `Volume` | Integer | Number of shares traded |

### 2.3 Scope

The dataset includes equities from multiple sectors to demonstrate generalisability:
- **Technology:** MSFT, AAPL, GOOGL, NVDA
- **Consumer Discretionary:** AMZN, TSLA
- **Financial Services:** JPM
- **Consumer Staples:** WMT
- **Healthcare:** JNJ

## 3. Methodology

### 3.1 Analytical Workflow

The project follows a structured data analysis pipeline consistent with industry practice (Wickham & Grolemund, 2017):

### 3.2 Technical Implementation

The application is constructed using the following Python ecosystem components:

| Component | Version | Purpose |
|-----------|---------|---------|
| Python | 3.10+ | Core programming language |
| pandas | ≥2.0 | Data manipulation and transformation |
| NumPy | ≥1.24 | Numerical computations |
| Streamlit | ≥1.28 | Web application framework |
| Plotly | ≥5.17 | Interactive visualisation |
| Altair | ≥5.0 | Declarative statistical graphics |
| yfinance | ≥0.2.28 | Yahoo Finance API interface |

### 3.3 Derived Metrics

The following technical indicators and risk metrics are computed:

**Moving Averages**
- $MA_{20} = \frac{1}{20}\sum_{i=t-19}^{t} P_i$ (20-day simple moving average)
- $MA_{60} = \frac{1}{60}\sum_{i=t-59}^{t} P_i$ (60-day simple moving average)

**Return Metrics**
- Daily Return: $R_t = \frac{P_t - P_{t-1}}{P_{t-1}} \times 100\%$
- Total Return: $TR = \frac{P_T - P_0}{P_0} \times 100\%$

**Risk Metrics**
- Volatility: $\sigma = \sqrt{\frac{1}{n-1}\sum_{i=1}^{n}(R_i - \bar{R})^2}$
- Sharpe Ratio: $SR = \frac{\bar{R} - R_f}{\sigma} \times \sqrt{252}$ (assuming $R_f = 0$ for simplicity)
- Maximum Drawdown: $MDD = \max_{t \in [0,T]} \left( \frac{\max_{s \in [0,t]} P_s - P_t}{\max_{s \in [0,t]} P_s} \right) \times 100\%$

**Technical Indicator**
- Relative Strength Index: $RSI = 100 - \frac{100}{1 + RS}$, where $RS = \frac{\text{Average Gain}}{\text{Average Loss}}$ over 14 periods

## 4. Key Findings

The dashboard enables the following analytical observations (illustrated using Microsoft Corporation [MSFT] data):

### 4.1 Performance Summary

| Metric | Value |
|--------|-------|
| Cumulative Return (1Y) | Dynamically computed |
| Annualised Volatility | Dynamically computed |
| Sharpe Ratio | Dynamically computed |
| Maximum Drawdown | Dynamically computed |

*Note: Exact values are generated interactively within the application based on user-selected parameters.*

### 4.2 Visual Insights

The multi-tab chart interface reveals:
- **Trend Identification:** Moving average crossovers provide visual signals of potential trend reversals
- **Volatility Clustering:** Daily return histograms exhibit the characteristic heavy tails common in financial time series
- **Volume-Volatility Relationship:** Elevated trading volume frequently coincides with increased price volatility, particularly around earnings announcements

### 4.3 Comparative Analysis

The tool supports cross-sectional comparison across multiple equities, facilitating sector-relative performance assessment.

## 5. Product Design and User Interaction

### 5.1 Interface Architecture

The dashboard employs a sidebar-primary content layout consistent with dashboard design principles (Few, 2006):

- **Control Panel (Sidebar):** Data source selection, stock ticker input, time range slider, indicator toggles
- **Main Display Area:** Key metrics cards, tabbed chart views, statistical tables, expandable data explorer

### 5.2 Interactivity Features

| Feature | User Benefit |
|---------|--------------|
| Dual Data Source | Toggle between stable offline CSV and real-time API data |
| Multi-Chart Views | Candlestick (trading), line (trend), area (accumulation) |
| Dynamic Time Range | Adjustable from 1 month to 5 years |
| Export Functionality | Download filtered datasets as CSV |
| Progressive Disclosure | Expandable sections for detailed data exploration |

### 5.3 Reproducibility

The project is structured for full reproducibility:

1. All dependencies are specified in `requirements.txt`
2. Local CSV files are included in the repository for offline testing
3. Relative file paths ensure cross-platform compatibility
4. `@st.cache_data` decorators optimise performance while maintaining data integrity

## 6. Limitations and Future Work

### 6.1 Current Limitations

- **API Rate Limiting:** Yahoo Finance imposes request throttling, potentially affecting the online data retrieval mode during repeated use
- **Univariate Focus:** The current implementation analyses single equities; portfolio-level analysis is not supported
- **Basic Forecasting:** Predictive modelling is beyond the current scope
- **Limited Asset Classes:** Analysis is restricted to equities; fixed income and derivatives are excluded

### 6.2 Proposed Enhancements

Future iterations may incorporate:
- **Portfolio Analytics:** Multi-asset correlation matrices and efficient frontier visualisation
- **Advanced Technical Indicators:** MACD, Bollinger Bands, Fibonacci retracements
- **Machine Learning Integration:** Simple ARIMA or LSTM models for directional forecasting
- **Cloud Deployment:** Transition from local execution to Streamlit Community Cloud for broader accessibility
- **Fundamental Data Integration:** Incorporation of financial statement metrics (P/E, P/B, ROE)

## 7. Conclusion

This project demonstrates the application of Python-based data analysis and interactive visualisation techniques to the domain of equity performance assessment. By prioritising user accessibility while maintaining analytical rigour, the dashboard serves as both a practical tool for retail investors and a pedagogical resource for finance education. The modular architecture facilitates future extension and adaptation to evolving analytical requirements.

## 8. References

Few, S. (2006). *Information Dashboard Design: The Effective Visual Communication of Data*. O'Reilly Media.

McKinney, W. (2010). Data Structures for Statistical Computing in Python. *Proceedings of the 9th Python in Science Conference*, pp. 51-56.

Wickham, H., & Grolemund, G. (2017). *R for Data Science: Import, Tidy, Transform, Visualize, and Model Data*. O'Reilly Media.

Yahoo Finance. (2026). *Historical Data API*. Available at: https://finance.yahoo.com

## Appendix A: Repository Structure
