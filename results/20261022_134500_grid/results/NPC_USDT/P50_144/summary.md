# EMA Hourly Continuation — NPC/USDT P50_144

**Symbol:** NPC/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 254 |
| net_profit_factor | 0.7060 |
| net_win_rate | 0.4882 |
| gross_profit_factor | 0.9577 |
| gross_win_rate | 0.4961 |
| sharpe_ratio | -2.2592 |
| sortino_ratio | -0.6854 |
| max_drawdown | 0.3733 |
| cagr | -0.2817 |
| net_avg_win | 70.5515 |
| net_avg_loss | -95.3257 |
| avg_hold_time_bars | 11.0433 |
| exposure | 0.2338 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
