# EMA Hourly Continuation — PONKE/USDT P8_12

**Symbol:** PONKE/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1104 |
| net_profit_factor | 0.2314 |
| net_win_rate | 0.3125 |
| gross_profit_factor | 0.6245 |
| gross_win_rate | 0.3569 |
| sharpe_ratio | -19.9459 |
| sortino_ratio | -12.8810 |
| max_drawdown | 0.9999 |
| cagr | -0.9989 |
| net_avg_win | 8.7248 |
| net_avg_loss | -17.1399 |
| avg_hold_time_bars | 2.0471 |
| exposure | 0.1868 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
