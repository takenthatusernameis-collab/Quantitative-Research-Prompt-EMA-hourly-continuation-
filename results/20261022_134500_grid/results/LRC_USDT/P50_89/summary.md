# EMA Hourly Continuation — LRC/USDT P50_89

**Symbol:** LRC/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 475 |
| net_profit_factor | 0.3687 |
| net_win_rate | 0.3895 |
| gross_profit_factor | 0.7370 |
| gross_win_rate | 0.4021 |
| sharpe_ratio | -9.1296 |
| sortino_ratio | -3.8290 |
| max_drawdown | 0.9239 |
| cagr | -0.8466 |
| net_avg_win | 29.1459 |
| net_avg_loss | -50.4313 |
| avg_hold_time_bars | 4.5642 |
| exposure | 0.1807 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
