# EMA Hourly Continuation — COOKIE/USDT P8_12

**Symbol:** COOKIE/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 983 |
| net_profit_factor | 0.2777 |
| net_win_rate | 0.3733 |
| gross_profit_factor | 0.7045 |
| gross_win_rate | 0.4191 |
| sharpe_ratio | -16.2347 |
| sortino_ratio | -9.8827 |
| max_drawdown | 0.9991 |
| cagr | -0.9938 |
| net_avg_win | 10.4645 |
| net_avg_loss | -22.4530 |
| avg_hold_time_bars | 2.1038 |
| exposure | 0.1723 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
