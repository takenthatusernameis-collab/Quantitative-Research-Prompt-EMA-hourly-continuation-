# EMA Hourly Continuation — GIGA/USDT P8_21

**Symbol:** GIGA/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 889 |
| net_profit_factor | 0.5401 |
| net_win_rate | 0.4173 |
| gross_profit_factor | 0.9408 |
| gross_win_rate | 0.4331 |
| sharpe_ratio | -10.4391 |
| sortino_ratio | -5.9362 |
| max_drawdown | 0.9823 |
| cagr | -0.9436 |
| net_avg_win | 31.0535 |
| net_avg_loss | -41.1816 |
| avg_hold_time_bars | 3.5208 |
| exposure | 0.2587 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
