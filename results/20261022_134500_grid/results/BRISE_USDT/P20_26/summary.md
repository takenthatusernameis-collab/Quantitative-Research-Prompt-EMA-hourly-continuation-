# EMA Hourly Continuation — BRISE/USDT P20_26

**Symbol:** BRISE/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 611 |
| net_profit_factor | 0.1344 |
| net_win_rate | 0.1997 |
| gross_profit_factor | 0.2951 |
| gross_win_rate | 0.2013 |
| sharpe_ratio | -17.6112 |
| sortino_ratio | -8.7024 |
| max_drawdown | 0.9966 |
| cagr | -0.9842 |
| net_avg_win | 12.6791 |
| net_avg_loss | -23.5434 |
| avg_hold_time_bars | 1.8805 |
| exposure | 0.0958 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
