# EMA Hourly Continuation — WILD/USDT P21_26

**Symbol:** WILD/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 601 |
| net_profit_factor | 0.3542 |
| net_win_rate | 0.3694 |
| gross_profit_factor | 0.8929 |
| gross_win_rate | 0.3977 |
| sharpe_ratio | -12.0953 |
| sortino_ratio | -5.6949 |
| max_drawdown | 0.9832 |
| cagr | -0.9486 |
| net_avg_win | 24.2822 |
| net_avg_loss | -40.1564 |
| avg_hold_time_bars | 2.7471 |
| exposure | 0.1376 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
