# EMA Hourly Continuation — XAVA/USDT P34_55

**Symbol:** XAVA/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 366 |
| net_profit_factor | 0.1320 |
| net_win_rate | 0.3197 |
| gross_profit_factor | 0.5826 |
| gross_win_rate | 0.3798 |
| sharpe_ratio | -12.4515 |
| sortino_ratio | -4.7980 |
| max_drawdown | 0.9760 |
| cagr | -0.9343 |
| net_avg_win | 12.6889 |
| net_avg_loss | -45.1581 |
| avg_hold_time_bars | 5.7404 |
| exposure | 0.1751 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
