# EMA Hourly Continuation — PEAQ/USDT P8_26

**Symbol:** PEAQ/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 767 |
| net_profit_factor | 0.5487 |
| net_win_rate | 0.4589 |
| gross_profit_factor | 0.9125 |
| gross_win_rate | 0.4707 |
| sharpe_ratio | -7.4487 |
| sortino_ratio | -3.9438 |
| max_drawdown | 0.9323 |
| cagr | -0.8477 |
| net_avg_win | 31.9198 |
| net_avg_loss | -49.3405 |
| avg_hold_time_bars | 4.6154 |
| exposure | 0.2950 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
