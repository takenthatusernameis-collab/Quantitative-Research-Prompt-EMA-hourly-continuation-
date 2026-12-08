# EMA Hourly Continuation — HMSTR/USDT P34_144

**Symbol:** HMSTR/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 298 |
| net_profit_factor | 0.5913 |
| net_win_rate | 0.4631 |
| gross_profit_factor | 0.8940 |
| gross_win_rate | 0.4732 |
| sharpe_ratio | -3.8631 |
| sortino_ratio | -1.2744 |
| max_drawdown | 0.5878 |
| cagr | -0.4554 |
| net_avg_win | 59.2357 |
| net_avg_loss | -86.4036 |
| avg_hold_time_bars | 15.6409 |
| exposure | 0.3884 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
