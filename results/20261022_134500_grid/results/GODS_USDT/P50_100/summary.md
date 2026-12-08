# EMA Hourly Continuation — GODS/USDT P50_100

**Symbol:** GODS/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 281 |
| net_profit_factor | 0.3746 |
| net_win_rate | 0.4093 |
| gross_profit_factor | 0.7340 |
| gross_win_rate | 0.4413 |
| sharpe_ratio | -6.2933 |
| sortino_ratio | -2.0178 |
| max_drawdown | 0.7512 |
| cagr | -0.6309 |
| net_avg_win | 38.7923 |
| net_avg_loss | -71.7341 |
| avg_hold_time_bars | 7.9751 |
| exposure | 0.1867 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
