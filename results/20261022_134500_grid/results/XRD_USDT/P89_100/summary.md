# EMA Hourly Continuation — XRD/USDT P89_100

**Symbol:** XRD/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 277 |
| net_profit_factor | 0.1347 |
| net_win_rate | 0.2888 |
| gross_profit_factor | 0.4156 |
| gross_win_rate | 0.3249 |
| sharpe_ratio | -10.6747 |
| sortino_ratio | -3.5509 |
| max_drawdown | 0.9318 |
| cagr | -0.8582 |
| net_avg_win | 18.1209 |
| net_avg_loss | -54.6254 |
| avg_hold_time_bars | 3.7581 |
| exposure | 0.0867 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
