# EMA Hourly Continuation — SUPRA/USDT P50_100

**Symbol:** SUPRA/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 441 |
| net_profit_factor | 0.4284 |
| net_win_rate | 0.3787 |
| gross_profit_factor | 0.6782 |
| gross_win_rate | 0.3878 |
| sharpe_ratio | -7.9660 |
| sortino_ratio | -3.1833 |
| max_drawdown | 0.8851 |
| cagr | -0.7896 |
| net_avg_win | 39.5645 |
| net_avg_loss | -56.2940 |
| avg_hold_time_bars | 4.5601 |
| exposure | 0.1676 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
