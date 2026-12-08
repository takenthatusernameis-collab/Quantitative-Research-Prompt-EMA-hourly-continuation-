# EMA Hourly Continuation — PNUT/USDT P12_20

**Symbol:** PNUT/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 824 |
| net_profit_factor | 0.3319 |
| net_win_rate | 0.3799 |
| gross_profit_factor | 0.8334 |
| gross_win_rate | 0.4284 |
| sharpe_ratio | -14.0099 |
| sortino_ratio | -7.7380 |
| max_drawdown | 0.9959 |
| cagr | -0.9812 |
| net_avg_win | 15.8065 |
| net_avg_loss | -29.1703 |
| avg_hold_time_bars | 2.5206 |
| exposure | 0.1717 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
