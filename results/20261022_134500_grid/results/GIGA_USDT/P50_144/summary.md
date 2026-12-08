# EMA Hourly Continuation — GIGA/USDT P50_144

**Symbol:** GIGA/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 293 |
| net_profit_factor | 0.5566 |
| net_win_rate | 0.4198 |
| gross_profit_factor | 0.7959 |
| gross_win_rate | 0.4232 |
| sharpe_ratio | -4.7575 |
| sortino_ratio | -1.5317 |
| max_drawdown | 0.6522 |
| cagr | -0.5246 |
| net_avg_win | 65.5012 |
| net_avg_loss | -85.1499 |
| avg_hold_time_bars | 11.5529 |
| exposure | 0.2798 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
