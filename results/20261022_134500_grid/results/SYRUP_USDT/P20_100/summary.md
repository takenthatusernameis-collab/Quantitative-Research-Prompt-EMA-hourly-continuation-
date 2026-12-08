# EMA Hourly Continuation — SYRUP/USDT P20_100

**Symbol:** SYRUP/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 293 |
| net_profit_factor | 0.6886 |
| net_win_rate | 0.4812 |
| gross_profit_factor | 0.9323 |
| gross_win_rate | 0.4846 |
| sharpe_ratio | -2.6005 |
| sortino_ratio | -0.8475 |
| max_drawdown | 0.4906 |
| cagr | -0.3292 |
| net_avg_win | 66.4879 |
| net_avg_loss | -89.5654 |
| avg_hold_time_bars | 22.0034 |
| exposure | 0.5329 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
