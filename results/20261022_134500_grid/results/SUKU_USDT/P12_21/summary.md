# EMA Hourly Continuation — SUKU/USDT P12_21

**Symbol:** SUKU/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1086 |
| net_profit_factor | 0.3870 |
| net_win_rate | 0.4079 |
| gross_profit_factor | 0.9733 |
| gross_win_rate | 0.4411 |
| sharpe_ratio | -10.7203 |
| sortino_ratio | -5.0178 |
| max_drawdown | 0.9984 |
| cagr | -0.9229 |
| net_avg_win | 14.2308 |
| net_avg_loss | -25.3316 |
| avg_hold_time_bars | 3.9144 |
| exposure | 0.1932 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
