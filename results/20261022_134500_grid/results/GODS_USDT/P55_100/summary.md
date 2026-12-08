# EMA Hourly Continuation — GODS/USDT P55_100

**Symbol:** GODS/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 268 |
| net_profit_factor | 0.4093 |
| net_win_rate | 0.4328 |
| gross_profit_factor | 0.8543 |
| gross_win_rate | 0.4701 |
| sharpe_ratio | -5.7178 |
| sortino_ratio | -1.7869 |
| max_drawdown | 0.7045 |
| cagr | -0.5878 |
| net_avg_win | 42.0003 |
| net_avg_loss | -78.3035 |
| avg_hold_time_bars | 7.2948 |
| exposure | 0.1629 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
