# 📈 Demand Forecasting ARIMA

<p align="center">
  <img src="https://img.shields.io/badge/python-3.8+-blue.svg" alt="Python">
  <img src="https://img.shields.io/badge/license-MIT-green.svg" alt="License">
  <img src="https://img.shields.io/badge/supply--chain-forecasting-orange.svg" alt="Topic">
  <img src="https://img.shields.io/badge/status-production--ready-brightgreen.svg" alt="Status">
</p>


*Time series demand forecasting using ARIMA/SARIMA models — from stationarity testing through model selection to multi-step prediction*

---

## 📋 Overview

**ARIMA** (AutoRegressive Integrated Moving Average) is the workhorse of statistical time series forecasting. In supply chain planning, accurate demand forecasting directly drives inventory optimization, production scheduling, and procurement planning — a 1% improvement in forecast accuracy can reduce safety stock by 10-15%.

This implementation provides a complete ARIMA/SARIMA forecasting pipeline: automated stationarity testing (ADF test), differencing for integration, ACF/PACF analysis for parameter selection, model fitting, and multi-step ahead forecasting with prediction intervals.

**Key capabilities:**
- Augmented Dickey-Fuller stationarity testing with automatic differencing
- ACF and PACF computation for AR and MA order selection
- ARIMA(p,d,q) model fitting with maximum likelihood estimation
- SARIMA extension for seasonal demand patterns
- Multi-step ahead forecasting with confidence intervals
- Forecast accuracy metrics: MAPE, RMSE, MAE, bias

---

## 🏗️ Architecture

```mermaid
flowchart LR
    A[📊 Historical\nDemand Data] --> B[📉 Stationarity\nTest ADF]
    B -->|Non-stationary| C[🔄 Differencing\nd=1 or d=2]
    B -->|Stationary| D[📐 ACF/PACF\nAnalysis]
    C --> D
    D --> E[🎯 ARIMA p,d,q\nModel Fitting]
    E --> F[🔍 Residual\nDiagnostics]
    F -->|White noise ✅| G[📈 Forecast\n+ Confidence Intervals]
    F -->|Pattern remains ❌| D

    style A fill:#e3f2fd
    style E fill:#fff9c4
    style G fill:#c8e6c9
```

---

## ❗ Problem Statement

### The Demand Forecasting Challenge

| Forecasting Approach | Pros | Cons | Typical MAPE |
|---------------------|------|------|-------------|
| **Naive/Last Period** | Simple | No trend/seasonality capture | 25-40% |
| **Moving Average** | Smooths noise | Lags trend changes | 18-30% |
| **Exponential Smoothing** | Trend + season | Limited pattern complexity | 12-22% |
| **ARIMA/SARIMA** | Flexible, rigorous | Requires stationarity | **8-18%** |
| **ML Ensemble** | Complex patterns | Needs large data, overfit risk | 7-15% |

ARIMA models the demand signal as a combination of its own past values (autoregression), past forecast errors (moving average), and differencing to achieve stationarity.

> *"Forecasting is the art of saying what will happen, and then explaining why it didn't."* — adapted from supply chain planning lore

---

## ✅ Solution Methodology

1. **Stationarity Testing** — Augmented Dickey-Fuller test; if non-stationary (p > 0.05), apply differencing (d=1 or d=2)
2. **Order Selection** — Examine ACF for MA order (q), PACF for AR order (p); use AIC/BIC for automated selection
3. **Model Fitting** — Maximum likelihood estimation of ARIMA(p,d,q) parameters on training set
4. **Diagnostic Checking** — Ljung-Box test on residuals; residuals should be white noise
5. **Forecasting** — Multi-step ahead prediction with 95% confidence intervals
6. **Accuracy Assessment** — MAPE, RMSE on hold-out test set

---

## 💻 Quick Start

### Prerequisites

| Requirement | Version |
|-------------|---------|
| Python | 3.8+ |
| pip | Latest |

### Installation

```bash
git clone https://github.com/virbahu/demand-forecasting-arima.git
cd demand-forecasting-arima
pip install -r requirements.txt
```

### Usage

```python
from demand_forecasting_arima import ARIMAForecaster

# Load 3 years of monthly demand data
forecaster = ARIMAForecaster()
forecaster.fit(historical_demand, order=(2,1,1))

# Forecast next 6 months with 95% confidence interval
forecast = forecaster.predict(horizon=6)
print(f"MAPE on test set: {forecaster.mape:.1f}%")
print(f"Next 6 months: {forecast['point_forecast']}")
print(f"Upper 95%:      {forecast['upper_95']}")
print(f"Lower 95%:      {forecast['lower_95']}")
```

---

## 📦 Dependencies

```
numpy
scipy
statsmodels
```

---

## 📚 Academic Foundation

| | |
|---|---|
| **Based on** | Professor Professor Rob Hyndman, Monash University |
| **Key Reference** | Box & Jenkins (1970) *Time Series Analysis: Forecasting and Control.* Holden-Day. | Hyndman & Athanasopoulos (2021) *Forecasting: Principles and Practice.* OTexts. |

---

---

## 👤 Author

**Virbahu Jain** — Founder & CEO, [Quantisage](https://quantisage.com)

> Building the AI Operating System for Scope 3 emissions management and supply chain decarbonization.

| | |
|---|---|
| 🎓 **Education** | MBA, Kellogg School of Management, Northwestern University |
| 🏭 **Experience** | 20+ years across manufacturing, life sciences, energy & public sector |
| 🌍 **Scope** | Supply chain operations on five continents |
| 📝 **Research** | Peer-reviewed publications on AI in sustainable supply chains |

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

Part of the **Quantisage Open Source Initiative** | AI × Supply Chain × Climate
