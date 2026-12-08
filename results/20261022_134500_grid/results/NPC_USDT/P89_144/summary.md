# EMA Hourly Continuation — NPC/USDT P89_144

**Symbol:** NPC/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 251 |
| net_profit_factor | 0.5661 |
| net_win_rate | 0.4741 |
| gross_profit_factor | 0.8973 |
| gross_win_rate | 0.4741 |
| sharpe_ratio | -3.7028 |
| sortino_ratio | -1.1089 |
| max_drawdown | 0.5296 |
| cagr | -0.4193 |
| net_avg_win | 57.5777 |
| net_avg_loss | -91.6854 |
| avg_hold_time_bars | 5.0916 |
| exposure | 0.1065 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
