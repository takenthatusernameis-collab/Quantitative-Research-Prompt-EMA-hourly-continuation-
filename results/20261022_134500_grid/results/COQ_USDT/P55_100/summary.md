# EMA Hourly Continuation — COQ/USDT P55_100

**Symbol:** COQ/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 403 |
| net_profit_factor | 0.3583 |
| net_win_rate | 0.3300 |
| gross_profit_factor | 0.5690 |
| gross_win_rate | 0.3325 |
| sharpe_ratio | -9.2620 |
| sortino_ratio | -3.5831 |
| max_drawdown | 0.9099 |
| cagr | -0.8240 |
| net_avg_win | 38.0946 |
| net_avg_loss | -52.3731 |
| avg_hold_time_bars | 3.9305 |
| exposure | 0.1320 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
