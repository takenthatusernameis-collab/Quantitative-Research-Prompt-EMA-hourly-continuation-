# EMA Hourly Continuation — C98/USDT P8_26

**Symbol:** C98/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 774 |
| net_profit_factor | 0.4814 |
| net_win_rate | 0.4276 |
| gross_profit_factor | 0.8723 |
| gross_win_rate | 0.4522 |
| sharpe_ratio | -9.8437 |
| sortino_ratio | -5.2165 |
| max_drawdown | 0.9754 |
| cagr | -0.9245 |
| net_avg_win | 27.2306 |
| net_avg_loss | -42.2635 |
| avg_hold_time_bars | 4.9987 |
| exposure | 0.3224 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
