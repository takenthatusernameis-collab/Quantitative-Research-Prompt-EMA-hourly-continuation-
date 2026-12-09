# EMA Hourly Continuation — SCR/USDT P20_26

**Symbol:** SCR/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 626 |
| net_profit_factor | 0.2584 |
| net_win_rate | 0.4058 |
| gross_profit_factor | 0.7485 |
| gross_win_rate | 0.4537 |
| sharpe_ratio | -12.1044 |
| sortino_ratio | -5.8768 |
| max_drawdown | 0.9857 |
| cagr | -0.9546 |
| net_avg_win | 13.5192 |
| net_avg_loss | -35.7237 |
| avg_hold_time_bars | 2.3275 |
| exposure | 0.1214 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
