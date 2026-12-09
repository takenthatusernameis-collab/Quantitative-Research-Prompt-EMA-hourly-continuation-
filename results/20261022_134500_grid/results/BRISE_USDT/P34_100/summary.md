# EMA Hourly Continuation — BRISE/USDT P34_100

**Symbol:** BRISE/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 463 |
| net_profit_factor | 0.3509 |
| net_win_rate | 0.3218 |
| gross_profit_factor | 0.5420 |
| gross_win_rate | 0.3218 |
| sharpe_ratio | -10.0045 |
| sortino_ratio | -4.1608 |
| max_drawdown | 0.9351 |
| cagr | -0.8599 |
| net_avg_win | 33.8254 |
| net_avg_loss | -45.7404 |
| avg_hold_time_bars | 7.0065 |
| exposure | 0.2703 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
