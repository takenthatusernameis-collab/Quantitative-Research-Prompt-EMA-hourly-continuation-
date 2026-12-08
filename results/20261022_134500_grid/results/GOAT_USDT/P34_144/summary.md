# EMA Hourly Continuation — GOAT/USDT P34_144

**Symbol:** GOAT/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 291 |
| net_profit_factor | 0.5801 |
| net_win_rate | 0.4502 |
| gross_profit_factor | 0.8710 |
| gross_win_rate | 0.4605 |
| sharpe_ratio | -4.1357 |
| sortino_ratio | -1.3446 |
| max_drawdown | 0.6050 |
| cagr | -0.4679 |
| net_avg_win | 61.3405 |
| net_avg_loss | -86.5738 |
| avg_hold_time_bars | 17.0687 |
| exposure | 0.4105 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
