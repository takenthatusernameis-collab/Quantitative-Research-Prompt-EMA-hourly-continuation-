# EMA Hourly Continuation — AVAIL/USDT P26_144

**Symbol:** AVAIL/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 296 |
| net_profit_factor | 0.4241 |
| net_win_rate | 0.3919 |
| gross_profit_factor | 0.6229 |
| gross_win_rate | 0.4020 |
| sharpe_ratio | -5.4714 |
| sortino_ratio | -1.7912 |
| max_drawdown | 0.7157 |
| cagr | -0.5720 |
| net_avg_win | 43.6304 |
| net_avg_loss | -66.2984 |
| avg_hold_time_bars | 20.0676 |
| exposure | 0.4950 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
