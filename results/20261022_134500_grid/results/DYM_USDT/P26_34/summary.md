# EMA Hourly Continuation — DYM/USDT P26_34

**Symbol:** DYM/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 533 |
| net_profit_factor | 0.3381 |
| net_win_rate | 0.4334 |
| gross_profit_factor | 0.9544 |
| gross_win_rate | 0.4822 |
| sharpe_ratio | -9.6195 |
| sortino_ratio | -4.2714 |
| max_drawdown | 0.9494 |
| cagr | -0.8853 |
| net_avg_win | 20.9763 |
| net_avg_loss | -47.4526 |
| avg_hold_time_bars | 2.9231 |
| exposure | 0.1298 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
