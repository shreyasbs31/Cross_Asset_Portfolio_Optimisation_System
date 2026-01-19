# 📈 Cross-Asset Portfolio Optimization System

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange.svg)](https://jupyter.org/)

A **production-ready systematic portfolio optimization system** leveraging **Hierarchical Risk Parity (HRP)** with **Regime Switching** and **Momentum Overlays** for cross-asset allocation across equities, commodities, and cryptocurrencies.

---

## 🎯 Key Results

| Metric | Portfolio | Benchmark (NASDAQ 100) | Improvement |
|--------|-----------|------------------------|-------------|
| **Total Return** | 148.08% | 97.50% | **+50.58pp** |
| **Annualized Return** | 17.56% | 12.88% | **+4.68pp** |
| **Sharpe Ratio** | 1.007 | 0.603 | **+66.7%** |
| **Sortino Ratio** | 1.022 | 0.639 | **+59.9%** |
| **Max Drawdown** | -34.45% | -39.05% | **+4.60pp** |
| **Volatility** | 17.45% | 21.35% | **-18.3%** |

*Backtested over 6.3 years (2018-2024) with 0.10% transaction costs and monthly rebalancing.*

---

## 🚀 Features

### Core Components
- **Hierarchical Risk Parity (HRP)**: Machine learning-based allocation using hierarchical clustering and inverse variance weighting
- **Regime Detection**: Adaptive volatility and correlation-based market regime classification (Risk-On/Risk-Off)
- **Momentum Overlays**: Bounded tactical tilts using 21-day and 63-day momentum signals
- **Walk-Forward Backtesting**: Rolling 252-day training windows with out-of-sample validation

### Risk Management
- Dynamic position sizing based on asset volatility
- Defensive reallocation during high-stress market regimes
- Position constraints (5-25% per asset)
- Transaction cost modeling (10 bps per trade)

### Asset Universe
| Asset Class | Instruments |
|------------|-------------|
| **Equities** | AAPL, AMZN, MSFT, TSLA, NVDA, META |
| **Commodities** | Gold Futures, Silver Futures, Crude Oil WTI |
| **Cryptocurrencies** | BTC/USD, ETH/USD |
| **Benchmark** | NASDAQ 100 Index |

---

## 📊 Methodology

### 1. Hierarchical Risk Parity (HRP)
Unlike traditional mean-variance optimization, HRP:
- Uses **hierarchical clustering** on correlation distance matrices
- Allocates via **recursive bisection** (inverse variance weighting)
- **No return forecasts** required – focuses purely on risk diversification
- Produces **stable, robust** allocations that survive regime changes

### 2. Regime Switching Logic
```
Risk-Off Trigger = (Volatility > 90th percentile) AND (Correlation > 90th percentile)
```
- Reduces crypto/high-vol exposure by 50%
- Boosts defensive assets (Gold, Silver) by 30%
- Uses expanding windows to avoid lookahead bias

### 3. Momentum Tilts
- **Top tercile momentum**: +2% weight tilt
- **Bottom tercile momentum**: -2% weight tilt
- Maximum tilt: ±3% (bounded to preserve HRP structure)

---

## 🛠️ Installation

### Prerequisites
- Python 3.9+
- Jupyter Notebook/Lab

### Quick Start

```bash
# Clone the repository
git clone https://github.com/yourusername/Cross-Asset-Portfolio-Optimization.git
cd Cross-Asset-Portfolio-Optimization

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Launch Jupyter Notebook
jupyter notebook Cross_Asset_Portfolio_Optimization.ipynb
```

---

## 🔽 Data Download

Raw datasets are intentionally excluded from the repository. To reproduce the analysis, use the supplied `scripts/download_data.py` which downloads historical price data (via `yfinance`) into a local `Datasets/` folder.

Example:

```bash
# create venv and install deps
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# download data into Datasets/ (this keeps large raw files out of git)
python scripts/download_data.py
```

You can also inspect `Datasets/sample/sample_prices.csv` for a small publishable example used in the notebook.


## 📁 Project Structure

```
Portfolio_Optimisation_System/
├── Cross_Asset_Portfolio_Optimization.ipynb  # Main analysis notebook
├── Datasets/                                  # Historical price data
│   ├── Apple Stock Price History.csv
│   ├── Amazon.com Stock Price History.csv
│   ├── Microsoft Stock Price History.csv
│   ├── Tesla Stock Price History.csv
│   ├── NVIDIA Stock Price History.csv
│   ├── Meta Platforms Stock Price History.csv
│   ├── Gold Futures Historical Data.csv
│   ├── Silver Futures Historical Data.csv
│   ├── Crude Oil WTI Futures Historical Data.csv
│   ├── BTC_USD Bitfinex Historical Data.csv
│   ├── ETH_USD Binance Historical Data.csv
│   └── Nasdaq 100 Historical Data.csv
├── requirements.txt                           # Python dependencies
├── README.md                                  # Project documentation
├── LICENSE                                    # MIT License
└── .gitignore                                 # Git ignore rules
```

---

## 📈 Performance Visualizations

The notebook generates comprehensive visualizations including:

- **Equity Curves**: Portfolio vs Benchmark performance over time
- **Drawdown Analysis**: Peak-to-trough decline comparison
- **Rolling Sharpe Ratios**: Time-varying risk-adjusted performance
- **Weight Evolution Heatmaps**: Portfolio allocation changes over time
- **Return Distributions**: Statistical comparison of returns
- **Correlation Matrices**: Asset relationship dendrograms

---

## 🔬 Technical Implementation

### Key Algorithms

```python
# Correlation to Distance Transformation
distance = np.sqrt((1 - correlation) / 2)

# Hierarchical Clustering
linkage_matrix = linkage(distance_condensed, method='ward')

# Recursive Bisection Weight Allocation
weight_i = weight_parent × (σ_i^(-1) / Σ σ_j^(-1))
```

### Backtesting Parameters
| Parameter | Value |
|-----------|-------|
| Training Window | 252 days |
| Rebalancing Frequency | Monthly (21 days) |
| Transaction Costs | 0.10% per trade |
| Initial Capital | $100,000 |
| Min/Max Position | 0.5% / 25% |

---

## 📚 Theoretical Foundation

### Why HRP Over Mean-Variance Optimization?

| Issue | Mean-Variance | HRP |
|-------|--------------|-----|
| **Estimation Error** | Highly sensitive | Robust |
| **Concentration Risk** | High | Low |
| **Weight Stability** | Unstable | Stable |
| **Return Forecasts** | Required | Not needed |
| **Matrix Inversion** | Required (ill-conditioned) | Not required |

### References
- López de Prado, M. (2016). *Building Diversified Portfolios that Outperform Out-of-Sample*
- Markowitz, H. (1952). *Portfolio Selection*
- Ward, J.H. (1963). *Hierarchical Grouping to Optimize an Objective Function*

---

## ⚠️ Disclaimer

This project is for **educational and research purposes only**. It is not financial advice. Past performance does not guarantee future results. Always conduct your own research and consult with qualified financial advisors before making investment decisions.

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👥 Authors

- **Shreyas B S** - *Lead Developer*
- **Dhruv Agrawal** - *Co-Developer*

---

## 🌟 Acknowledgments

- Data sourced from Yahoo Finance, Investing.com, Bitfinex, and Binance
- Inspired by research in quantitative portfolio management
- Built with Python scientific computing ecosystem (NumPy, Pandas, SciPy, Matplotlib)

---

<p align="center">
  <b>⭐ Star this repository if you found it helpful!</b>
</p>
