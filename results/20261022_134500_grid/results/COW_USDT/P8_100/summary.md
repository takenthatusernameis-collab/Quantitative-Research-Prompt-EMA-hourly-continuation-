# EMA Hourly Continuation — COW/USDT P8_100

**Symbol:** COW/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 312 |
| net_profit_factor | 0.6982 |
| net_win_rate | 0.4936 |
| gross_profit_factor | 0.9789 |
| gross_win_rate | 0.4968 |
| sharpe_ratio | -2.5649 |
| sortino_ratio | -0.8678 |
| max_drawdown | 0.4357 |
| cagr | -0.3330 |
| net_avg_win | 64.3613 |
| net_avg_loss | -89.8432 |
| avg_hold_time_bars | 26.4103 |
| exposure | 0.6812 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
