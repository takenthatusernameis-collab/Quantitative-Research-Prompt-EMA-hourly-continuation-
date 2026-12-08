# EMA Hourly Continuation — ACT/USDT P20_100

**Symbol:** ACT/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 287 |
| net_profit_factor | 0.6154 |
| net_win_rate | 0.4390 |
| gross_profit_factor | 0.8140 |
| gross_win_rate | 0.4460 |
| sharpe_ratio | -3.5571 |
| sortino_ratio | -1.1533 |
| max_drawdown | 0.5357 |
| cagr | -0.4141 |
| net_avg_win | 65.9267 |
| net_avg_loss | -83.8455 |
| avg_hold_time_bars | 18.7422 |
| exposure | 0.4482 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
