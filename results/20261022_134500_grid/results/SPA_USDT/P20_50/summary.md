# EMA Hourly Continuation — SPA/USDT P20_50

**Symbol:** SPA/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 502 |
| net_profit_factor | 0.3154 |
| net_win_rate | 0.3825 |
| gross_profit_factor | 0.6808 |
| gross_win_rate | 0.4084 |
| sharpe_ratio | -9.9075 |
| sortino_ratio | -4.2780 |
| max_drawdown | 0.9454 |
| cagr | -0.8789 |
| net_avg_win | 22.6656 |
| net_avg_loss | -44.5056 |
| avg_hold_time_bars | 5.9880 |
| exposure | 0.2505 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
