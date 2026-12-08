# EMA Hourly Continuation — PONKE/USDT P34_55

**Symbol:** PONKE/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 599 |
| net_profit_factor | 0.4217 |
| net_win_rate | 0.3923 |
| gross_profit_factor | 0.8869 |
| gross_win_rate | 0.4157 |
| sharpe_ratio | -10.3338 |
| sortino_ratio | -4.8473 |
| max_drawdown | 0.9633 |
| cagr | -0.9072 |
| net_avg_win | 29.8674 |
| net_avg_loss | -45.7237 |
| avg_hold_time_bars | 2.7713 |
| exposure | 0.1372 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
