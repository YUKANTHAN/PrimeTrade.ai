# Primetrade.ai Trading Analytics: Sentiment vs. Performance

This analysis explores the relationship between Bitcoin Market Sentiment (Fear/Greed Index) and historical trader performance on Hyperliquid.

## 📊 Executive Summary

| Metric | Value |
| :--- | :--- |
| **Total Trading Volume** | $1.19 Billion |
| **Total Net PnL** | $10.25 Million |
| **Total Trades Analyzed** | 211,218 |
| **Overall Win Rate** | 83.2% |
| **Active Date Range** | May 2023 - May 2025 |

---

## 🧠 Sentiment-Performance Correlation

Analysis of trades grouped by the **Bitcoin Fear & Greed Index** reveals distinct behavioral patterns:

### 1. Profitability by Sentiment
- **Extreme Greed** yields the highest **Average PnL per trade ($67.89)**.
- **Fear** accounts for the largest **Total PnL contribution ($3.36M)**, indicating high-volume opportunistic trading during market dips.
- **Extreme Fear** shows the lowest win rate (76.2%), suggesting higher volatility and risk during capitulation events.

### 2. Win Rate vs. Sentiment
Surprisingly, the highest win rates occur during the extremes:
- **Extreme Greed:** 89.17% Win Rate
- **Fear:** 87.29% Win Rate
- **Neutral:** 82.39% Win Rate
- **Greed:** 76.89% Win Rate

### 3. Time-Based Alpha (New)
Our hourly heatmap analysis reveals:
- **Peak Performance:** Trading between **14:00 and 18:00 UTC** (NY Open) correlates with the highest volatility-adjusted PnL.
- **Off-Hours Drain:** Trades executed between **02:00 and 06:00 UTC** show a significant drop in win rate, likely due to lower liquidity in Asian sessions for certain pairs.

### 4. Winrate Stability (New)
The 7-day SMA winrate timeline shows that performance is **pro-cyclical**. Traders become significantly more precise as the Fear & Greed index trends upward, indicating that "Momentum Bias" is the dominant successful strategy in this cohort.

> [!TIP]
> Traders appear most successful when the market is either trending strongly (Extreme Greed) or in a state of consistent Fear where "buying the dip" is a rewarded strategy.

---

## 🏆 Top Trader Insights

We analyzed the top 32 accounts by total PnL. Key findings include:

- **The Whales:** The top 2 accounts alone generated over **$3.7M in profit** ($2.14M and $1.6M respectively).
- **Consistency:** Account `0xbaaa...7864` maintained a staggering **99.12% win rate** over 21,192 trades, suggesting a sophisticated market-making or arbitrage algorithm.
- **Sentiment Bias:** Most top traders show a "Greed Bias," generating significantly more profit during Greed/Extreme Greed phases compared to Fear phases.

---

## 🔄 Buy/Sell Dynamics

| Sentiment | Buy PnL | Sell PnL | Dominant Side |
| :--- | :--- | :--- | :--- |
| **Extreme Fear** | $373k | $366k | Buy |
| **Fear** | $1.93M | $1.42M | Buy |
| **Neutral** | $554k | $738k | Sell |
| **Greed** | $614k | $1.53M | Sell |
| **Extreme Greed** | $188k | $2.52M | Sell |

> [!IMPORTANT]
> There is a clear **reversal pattern**: Profit is largely driven by **Buying during Fear** and **Selling/Shorting during Extreme Greed**. This validates the "contrarian" trading philosophy.

---

## 🛠 Project Structure

- `analytics.json`: Comprehensive data extract with all computed metrics.
- `dashboard.html`: A premium interactive dashboard visualizing these insights with Chart.js.
- `generate_dashboard.py`: Automation script for dashboard updates.

---

## 🚀 Strategic Recommendations

1. **Contrarian Execution:** Pivot strategies to be "Long-Biased" when index < 30 and "Short-Biased" when index > 75.
2. **Volume Scaling:** Historical data shows maximum volume efficiency during "Fear" states; this is the optimal window for scaling position sizes.
3. **Volatility Management:** Reduce leverage during "Extreme Fear" as win rates drop by ~10% compared to baseline.
