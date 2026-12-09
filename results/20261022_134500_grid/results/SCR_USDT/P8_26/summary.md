# EMA Hourly Continuation — SCR/USDT P8_26

**Symbol:** SCR/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 816 |
| net_profit_factor | 0.4127 |
| net_win_rate | 0.4461 |
| gross_profit_factor | 0.7911 |
| gross_win_rate | 0.4657 |
| sharpe_ratio | -9.7305 |
| sortino_ratio | -5.2691 |
| max_drawdown | 0.9746 |
| cagr | -0.9297 |
| net_avg_win | 18.7998 |
| net_avg_loss | -36.6812 |
| avg_hold_time_bars | 3.8603 |
| exposure | 0.2625 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
