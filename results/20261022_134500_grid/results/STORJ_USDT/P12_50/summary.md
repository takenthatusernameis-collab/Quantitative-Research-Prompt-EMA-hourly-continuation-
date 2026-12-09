# EMA Hourly Continuation — STORJ/USDT P12_50

**Symbol:** STORJ/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 654 |
| net_profit_factor | 0.4112 |
| net_win_rate | 0.3960 |
| gross_profit_factor | 0.7987 |
| gross_win_rate | 0.4113 |
| sharpe_ratio | -9.8505 |
| sortino_ratio | -4.7853 |
| max_drawdown | 0.9622 |
| cagr | -0.9056 |
| net_avg_win | 25.9036 |
| net_avg_loss | -41.3035 |
| avg_hold_time_bars | 6.5933 |
| exposure | 0.3593 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
