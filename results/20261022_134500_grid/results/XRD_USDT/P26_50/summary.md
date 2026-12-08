# EMA Hourly Continuation — XRD/USDT P26_50

**Symbol:** XRD/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 475 |
| net_profit_factor | 0.3051 |
| net_win_rate | 0.3642 |
| gross_profit_factor | 0.5791 |
| gross_win_rate | 0.3705 |
| sharpe_ratio | -9.8242 |
| sortino_ratio | -4.0930 |
| max_drawdown | 0.9455 |
| cagr | -0.8732 |
| net_avg_win | 23.8776 |
| net_avg_loss | -44.8346 |
| avg_hold_time_bars | 5.8000 |
| exposure | 0.2296 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
