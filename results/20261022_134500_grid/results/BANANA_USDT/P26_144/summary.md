# EMA Hourly Continuation — BANANA/USDT P26_144

**Symbol:** BANANA/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 262 |
| net_profit_factor | 0.7117 |
| net_win_rate | 0.5000 |
| gross_profit_factor | 1.0377 |
| gross_win_rate | 0.5076 |
| sharpe_ratio | -2.3584 |
| sortino_ratio | -0.7212 |
| max_drawdown | 0.4412 |
| cagr | -0.2943 |
| net_avg_win | 71.9945 |
| net_avg_loss | -101.1551 |
| avg_hold_time_bars | 23.9084 |
| exposure | 0.5178 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
