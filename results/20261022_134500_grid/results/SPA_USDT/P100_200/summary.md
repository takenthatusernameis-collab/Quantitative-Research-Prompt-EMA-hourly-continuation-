# EMA Hourly Continuation — SPA/USDT P100_200

**Symbol:** SPA/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 266 |
| net_profit_factor | 0.3826 |
| net_win_rate | 0.3985 |
| gross_profit_factor | 0.6891 |
| gross_win_rate | 0.4098 |
| sharpe_ratio | -6.1946 |
| sortino_ratio | -1.9274 |
| max_drawdown | 0.7428 |
| cagr | -0.6137 |
| net_avg_win | 42.5724 |
| net_avg_loss | -73.7181 |
| avg_hold_time_bars | 11.1353 |
| exposure | 0.2468 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
