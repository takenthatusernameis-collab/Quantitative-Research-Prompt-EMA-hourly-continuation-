# EMA Hourly Continuation — VIRTUAL/USDT P89_100

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 315 |
| net_profit_factor | 0.3634 |
| net_win_rate | 0.4381 |
| gross_profit_factor | 0.8673 |
| gross_win_rate | 0.4635 |
| sharpe_ratio | -7.5369 |
| sortino_ratio | -2.5825 |
| max_drawdown | 0.8428 |
| cagr | -0.7362 |
| net_avg_win | 34.8050 |
| net_avg_loss | -74.6657 |
| avg_hold_time_bars | 2.1079 |
| exposure | 0.0549 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
