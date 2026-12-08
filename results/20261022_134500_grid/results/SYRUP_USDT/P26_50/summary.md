# EMA Hourly Continuation — SYRUP/USDT P26_50

**Symbol:** SYRUP/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 499 |
| net_profit_factor | 0.4739 |
| net_win_rate | 0.4569 |
| gross_profit_factor | 0.8641 |
| gross_win_rate | 0.4810 |
| sharpe_ratio | -6.5521 |
| sortino_ratio | -2.7632 |
| max_drawdown | 0.8578 |
| cagr | -0.7478 |
| net_avg_win | 33.6127 |
| net_avg_loss | -59.6732 |
| avg_hold_time_bars | 4.6333 |
| exposure | 0.1911 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
