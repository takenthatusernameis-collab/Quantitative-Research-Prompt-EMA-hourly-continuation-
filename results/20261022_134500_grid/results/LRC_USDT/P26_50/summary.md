# EMA Hourly Continuation — LRC/USDT P26_50

**Symbol:** LRC/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 659 |
| net_profit_factor | 0.3730 |
| net_win_rate | 0.3733 |
| gross_profit_factor | 0.8224 |
| gross_win_rate | 0.3976 |
| sharpe_ratio | -12.1750 |
| sortino_ratio | -6.0168 |
| max_drawdown | 0.9845 |
| cagr | -0.9521 |
| net_avg_win | 23.8028 |
| net_avg_loss | -38.0136 |
| avg_hold_time_bars | 3.5615 |
| exposure | 0.1956 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
