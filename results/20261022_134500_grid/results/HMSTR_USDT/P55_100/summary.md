# EMA Hourly Continuation — HMSTR/USDT P55_100

**Symbol:** HMSTR/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 374 |
| net_profit_factor | 0.4724 |
| net_win_rate | 0.4626 |
| gross_profit_factor | 0.9031 |
| gross_win_rate | 0.4759 |
| sharpe_ratio | -6.0289 |
| sortino_ratio | -2.2234 |
| max_drawdown | 0.7916 |
| cagr | -0.6680 |
| net_avg_win | 40.3215 |
| net_avg_loss | -73.4677 |
| avg_hold_time_bars | 5.0829 |
| exposure | 0.1584 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
