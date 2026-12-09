# EMA Hourly Continuation — STORJ/USDT P8_26

**Symbol:** STORJ/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 847 |
| net_profit_factor | 0.3542 |
| net_win_rate | 0.3754 |
| gross_profit_factor | 0.7494 |
| gross_win_rate | 0.4073 |
| sharpe_ratio | -12.9876 |
| sortino_ratio | -7.2512 |
| max_drawdown | 0.9926 |
| cagr | -0.9721 |
| net_avg_win | 17.1205 |
| net_avg_loss | -29.0550 |
| avg_hold_time_bars | 4.4073 |
| exposure | 0.3111 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
