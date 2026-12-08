# EMA Hourly Continuation — GIGA/USDT P55_100

**Symbol:** GIGA/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 350 |
| net_profit_factor | 0.4736 |
| net_win_rate | 0.4000 |
| gross_profit_factor | 0.7448 |
| gross_win_rate | 0.4029 |
| sharpe_ratio | -6.5284 |
| sortino_ratio | -2.3247 |
| max_drawdown | 0.7863 |
| cagr | -0.6729 |
| net_avg_win | 50.5428 |
| net_avg_loss | -71.1399 |
| avg_hold_time_bars | 5.4800 |
| exposure | 0.1585 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
