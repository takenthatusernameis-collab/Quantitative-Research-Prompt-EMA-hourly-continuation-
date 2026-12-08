# EMA Hourly Continuation — PORTAL/USDT P50_89

**Symbol:** PORTAL/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 443 |
| net_profit_factor | 0.5045 |
| net_win_rate | 0.4447 |
| gross_profit_factor | 0.8498 |
| gross_win_rate | 0.4537 |
| sharpe_ratio | -6.1847 |
| sortino_ratio | -2.4918 |
| max_drawdown | 0.8127 |
| cagr | -0.6979 |
| net_avg_win | 41.6591 |
| net_avg_loss | -66.1221 |
| avg_hold_time_bars | 4.5034 |
| exposure | 0.1663 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
