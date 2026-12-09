# EMA Hourly Continuation — TOKEN/USDT P89_200

**Symbol:** TOKEN/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 232 |
| net_profit_factor | 0.6337 |
| net_win_rate | 0.4828 |
| gross_profit_factor | 0.9347 |
| gross_win_rate | 0.4871 |
| sharpe_ratio | -2.9012 |
| sortino_ratio | -0.8461 |
| max_drawdown | 0.4781 |
| cagr | -0.3297 |
| net_avg_win | 65.1571 |
| net_avg_loss | -95.9716 |
| avg_hold_time_bars | 11.7888 |
| exposure | 0.2279 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
