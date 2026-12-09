# EMA Hourly Continuation — SPA/USDT P12_26

**Symbol:** SPA/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 610 |
| net_profit_factor | 0.2668 |
| net_win_rate | 0.3328 |
| gross_profit_factor | 0.6673 |
| gross_win_rate | 0.3508 |
| sharpe_ratio | -13.6277 |
| sortino_ratio | -6.5490 |
| max_drawdown | 0.9907 |
| cagr | -0.9655 |
| net_avg_win | 17.7485 |
| net_avg_loss | -33.1781 |
| avg_hold_time_bars | 4.1033 |
| exposure | 0.2086 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
