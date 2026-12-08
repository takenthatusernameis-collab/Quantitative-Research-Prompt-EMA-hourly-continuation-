# EMA Hourly Continuation — ORAI/USDT P12_144

**Symbol:** ORAI/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 345 |
| net_profit_factor | 0.8126 |
| net_win_rate | 0.5043 |
| gross_profit_factor | 1.0607 |
| gross_win_rate | 0.5101 |
| sharpe_ratio | -1.7480 |
| sortino_ratio | -0.6249 |
| max_drawdown | 0.3953 |
| cagr | -0.2554 |
| net_avg_win | 82.8292 |
| net_avg_loss | -103.7164 |
| avg_hold_time_bars | 21.7101 |
| exposure | 0.6242 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
