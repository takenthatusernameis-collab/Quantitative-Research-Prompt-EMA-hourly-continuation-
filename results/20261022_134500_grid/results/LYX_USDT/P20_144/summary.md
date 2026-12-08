# EMA Hourly Continuation — LYX/USDT P20_144

**Symbol:** LYX/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 358 |
| net_profit_factor | 0.6259 |
| net_win_rate | 0.4469 |
| gross_profit_factor | 0.8306 |
| gross_win_rate | 0.4525 |
| sharpe_ratio | -3.8004 |
| sortino_ratio | -1.3715 |
| max_drawdown | 0.6179 |
| cagr | -0.4744 |
| net_avg_win | 61.2422 |
| net_avg_loss | -79.0670 |
| avg_hold_time_bars | 18.0754 |
| exposure | 0.5393 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
