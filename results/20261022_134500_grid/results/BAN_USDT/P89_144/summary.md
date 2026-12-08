# EMA Hourly Continuation — BAN/USDT P89_144

**Symbol:** BAN/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 341 |
| net_profit_factor | 0.3882 |
| net_win_rate | 0.3842 |
| gross_profit_factor | 0.7983 |
| gross_win_rate | 0.4399 |
| sharpe_ratio | -7.8877 |
| sortino_ratio | -2.7743 |
| max_drawdown | 0.8609 |
| cagr | -0.7601 |
| net_avg_win | 41.5862 |
| net_avg_loss | -66.8233 |
| avg_hold_time_bars | 5.1730 |
| exposure | 0.1470 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
