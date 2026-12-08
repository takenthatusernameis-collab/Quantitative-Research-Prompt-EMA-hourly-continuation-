# EMA Hourly Continuation — NPC/USDT P50_55

**Symbol:** NPC/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 373 |
| net_profit_factor | 0.3168 |
| net_win_rate | 0.3861 |
| gross_profit_factor | 0.7882 |
| gross_win_rate | 0.4209 |
| sharpe_ratio | -9.5539 |
| sortino_ratio | -3.5860 |
| max_drawdown | 0.9264 |
| cagr | -0.8511 |
| net_avg_win | 29.8282 |
| net_avg_loss | -59.2107 |
| avg_hold_time_bars | 2.1233 |
| exposure | 0.0660 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
