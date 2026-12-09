# EMA Hourly Continuation — DENT/USDT P8_26

**Symbol:** DENT/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1003 |
| net_profit_factor | 0.3743 |
| net_win_rate | 0.3330 |
| gross_profit_factor | 0.6900 |
| gross_win_rate | 0.3450 |
| sharpe_ratio | -15.1506 |
| sortino_ratio | -9.1462 |
| max_drawdown | 0.9979 |
| cagr | -0.9889 |
| net_avg_win | 17.8703 |
| net_avg_loss | -23.8379 |
| avg_hold_time_bars | 4.0150 |
| exposure | 0.3356 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
