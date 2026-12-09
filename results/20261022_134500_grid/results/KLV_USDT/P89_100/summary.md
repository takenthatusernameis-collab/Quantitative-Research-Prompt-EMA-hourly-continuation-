# EMA Hourly Continuation — KLV/USDT P89_100

**Symbol:** KLV/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 268 |
| net_profit_factor | 0.1695 |
| net_win_rate | 0.3134 |
| gross_profit_factor | 0.5305 |
| gross_win_rate | 0.3433 |
| sharpe_ratio | -10.3837 |
| sortino_ratio | -3.4156 |
| max_drawdown | 0.9279 |
| cagr | -0.8470 |
| net_avg_win | 22.4375 |
| net_avg_loss | -60.4364 |
| avg_hold_time_bars | 6.1343 |
| exposure | 0.1370 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
