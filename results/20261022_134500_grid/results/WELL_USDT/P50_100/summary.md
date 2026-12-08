# EMA Hourly Continuation — WELL/USDT P50_100

**Symbol:** WELL/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 300 |
| net_profit_factor | 0.4622 |
| net_win_rate | 0.4233 |
| gross_profit_factor | 0.8210 |
| gross_win_rate | 0.4433 |
| sharpe_ratio | -5.8280 |
| sortino_ratio | -1.9386 |
| max_drawdown | 0.7305 |
| cagr | -0.6135 |
| net_avg_win | 49.2763 |
| net_avg_loss | -78.2570 |
| avg_hold_time_bars | 7.3933 |
| exposure | 0.1848 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
