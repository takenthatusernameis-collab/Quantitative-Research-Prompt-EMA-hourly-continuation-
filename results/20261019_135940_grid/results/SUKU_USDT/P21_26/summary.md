# EMA Hourly Continuation — SUKU/USDT P21_26

**Symbol:** SUKU/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 947 |
| net_profit_factor | 0.1895 |
| net_win_rate | 0.3189 |
| gross_profit_factor | 0.6418 |
| gross_win_rate | 0.3865 |
| sharpe_ratio | -13.5261 |
| sortino_ratio | -6.0779 |
| max_drawdown | 0.9997 |
| cagr | -0.9605 |
| net_avg_win | 7.7401 |
| net_avg_loss | -19.1233 |
| avg_hold_time_bars | 3.5069 |
| exposure | 0.1510 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
