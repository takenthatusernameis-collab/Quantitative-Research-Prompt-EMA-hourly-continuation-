# EMA Hourly Continuation — NATIX/USDT P100_144

**Symbol:** NATIX/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 256 |
| net_profit_factor | 0.3792 |
| net_win_rate | 0.4023 |
| gross_profit_factor | 0.7005 |
| gross_win_rate | 0.4102 |
| sharpe_ratio | -5.9090 |
| sortino_ratio | -1.7892 |
| max_drawdown | 0.7147 |
| cagr | -0.5925 |
| net_avg_win | 41.9642 |
| net_avg_loss | -74.4960 |
| avg_hold_time_bars | 5.9805 |
| exposure | 0.1276 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
