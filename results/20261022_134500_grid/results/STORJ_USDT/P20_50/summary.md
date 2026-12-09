# EMA Hourly Continuation — STORJ/USDT P20_50

**Symbol:** STORJ/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 583 |
| net_profit_factor | 0.3706 |
| net_win_rate | 0.3808 |
| gross_profit_factor | 0.8328 |
| gross_win_rate | 0.4168 |
| sharpe_ratio | -10.2669 |
| sortino_ratio | -4.7534 |
| max_drawdown | 0.9605 |
| cagr | -0.9029 |
| net_avg_win | 25.4305 |
| net_avg_loss | -42.2040 |
| avg_hold_time_bars | 4.8679 |
| exposure | 0.2365 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
