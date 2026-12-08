# EMA Hourly Continuation — F/USDT P50_100

**Symbol:** F/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 354 |
| net_profit_factor | 0.4780 |
| net_win_rate | 0.4209 |
| gross_profit_factor | 0.8390 |
| gross_win_rate | 0.4379 |
| sharpe_ratio | -6.5497 |
| sortino_ratio | -2.3564 |
| max_drawdown | 0.7965 |
| cagr | -0.6873 |
| net_avg_win | 48.9595 |
| net_avg_loss | -74.4398 |
| avg_hold_time_bars | 6.9463 |
| exposure | 0.2049 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
