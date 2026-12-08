# EMA Hourly Continuation — LRC/USDT P26_100

**Symbol:** LRC/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 503 |
| net_profit_factor | 0.4463 |
| net_win_rate | 0.4135 |
| gross_profit_factor | 0.7503 |
| gross_win_rate | 0.4254 |
| sharpe_ratio | -7.3895 |
| sortino_ratio | -3.1477 |
| max_drawdown | 0.8792 |
| cagr | -0.7850 |
| net_avg_win | 34.0303 |
| net_avg_loss | -53.7630 |
| avg_hold_time_bars | 8.0477 |
| exposure | 0.3373 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
