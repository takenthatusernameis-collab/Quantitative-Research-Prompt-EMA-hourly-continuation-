# EMA Hourly Continuation — KRL/USDT P12_50

**Symbol:** KRL/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 275 |
| net_profit_factor | 0.2842 |
| net_win_rate | 0.3927 |
| gross_profit_factor | 0.9503 |
| gross_win_rate | 0.4836 |
| sharpe_ratio | -8.7068 |
| sortino_ratio | -2.8232 |
| max_drawdown | 0.8872 |
| cagr | -0.7901 |
| net_avg_win | 32.4329 |
| net_avg_loss | -73.7958 |
| avg_hold_time_bars | 19.4218 |
| exposure | 0.4451 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
