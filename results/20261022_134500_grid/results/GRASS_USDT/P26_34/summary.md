# EMA Hourly Continuation — GRASS/USDT P26_34

**Symbol:** GRASS/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 628 |
| net_profit_factor | 0.4001 |
| net_win_rate | 0.4379 |
| gross_profit_factor | 0.9968 |
| gross_win_rate | 0.4713 |
| sharpe_ratio | -9.5126 |
| sortino_ratio | -4.5602 |
| max_drawdown | 0.9573 |
| cagr | -0.9000 |
| net_avg_win | 23.2160 |
| net_avg_loss | -45.2054 |
| avg_hold_time_bars | 2.2659 |
| exposure | 0.1186 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
