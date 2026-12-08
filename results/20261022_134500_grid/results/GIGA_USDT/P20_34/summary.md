# EMA Hourly Continuation — GIGA/USDT P20_34

**Symbol:** GIGA/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 623 |
| net_profit_factor | 0.4478 |
| net_win_rate | 0.3836 |
| gross_profit_factor | 0.7797 |
| gross_win_rate | 0.4077 |
| sharpe_ratio | -9.9249 |
| sortino_ratio | -4.7559 |
| max_drawdown | 0.9594 |
| cagr | -0.8995 |
| net_avg_win | 32.5114 |
| net_avg_loss | -45.1860 |
| avg_hold_time_bars | 3.4735 |
| exposure | 0.1789 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
