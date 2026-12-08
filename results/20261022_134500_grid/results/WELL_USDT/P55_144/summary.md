# EMA Hourly Continuation — WELL/USDT P55_144

**Symbol:** WELL/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 236 |
| net_profit_factor | 0.5428 |
| net_win_rate | 0.4322 |
| gross_profit_factor | 0.8642 |
| gross_win_rate | 0.4576 |
| sharpe_ratio | -4.1877 |
| sortino_ratio | -1.2294 |
| max_drawdown | 0.5632 |
| cagr | -0.4461 |
| net_avg_win | 64.5885 |
| net_avg_loss | -90.5683 |
| avg_hold_time_bars | 13.3941 |
| exposure | 0.2634 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
