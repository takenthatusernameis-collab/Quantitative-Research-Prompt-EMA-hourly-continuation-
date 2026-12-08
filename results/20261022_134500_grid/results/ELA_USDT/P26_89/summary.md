# EMA Hourly Continuation — ELA/USDT P26_89

**Symbol:** ELA/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 475 |
| net_profit_factor | 0.4034 |
| net_win_rate | 0.4147 |
| gross_profit_factor | 0.6978 |
| gross_win_rate | 0.4253 |
| sharpe_ratio | -7.0315 |
| sortino_ratio | -2.9194 |
| max_drawdown | 0.8564 |
| cagr | -0.7560 |
| net_avg_win | 29.3499 |
| net_avg_loss | -51.5596 |
| avg_hold_time_bars | 7.9368 |
| exposure | 0.3142 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
