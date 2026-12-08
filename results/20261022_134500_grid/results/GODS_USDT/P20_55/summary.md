# EMA Hourly Continuation — GODS/USDT P20_55

**Symbol:** GODS/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 411 |
| net_profit_factor | 0.4070 |
| net_win_rate | 0.4550 |
| gross_profit_factor | 0.8225 |
| gross_win_rate | 0.4793 |
| sharpe_ratio | -6.4756 |
| sortino_ratio | -2.5049 |
| max_drawdown | 0.8153 |
| cagr | -0.7069 |
| net_avg_win | 29.8692 |
| net_avg_loss | -61.2683 |
| avg_hold_time_bars | 7.4453 |
| exposure | 0.2550 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
