# EMA Hourly Continuation — LUMIA/USDT P8_89

**Symbol:** LUMIA/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 401 |
| net_profit_factor | 0.7164 |
| net_win_rate | 0.5087 |
| gross_profit_factor | 1.0480 |
| gross_win_rate | 0.5162 |
| sharpe_ratio | -2.5745 |
| sortino_ratio | -0.9816 |
| max_drawdown | 0.5068 |
| cagr | -0.3713 |
| net_avg_win | 58.6053 |
| net_avg_loss | -84.7067 |
| avg_hold_time_bars | 18.8005 |
| exposure | 0.6231 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
