# EMA Hourly Continuation — NPC/USDT P8_55

**Symbol:** NPC/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 566 |
| net_profit_factor | 0.6750 |
| net_win_rate | 0.4841 |
| gross_profit_factor | 0.9407 |
| gross_win_rate | 0.4876 |
| sharpe_ratio | -3.9904 |
| sortino_ratio | -1.8127 |
| max_drawdown | 0.7016 |
| cagr | -0.5794 |
| net_avg_win | 52.6515 |
| net_avg_loss | -73.1961 |
| avg_hold_time_bars | 9.5760 |
| exposure | 0.4517 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
