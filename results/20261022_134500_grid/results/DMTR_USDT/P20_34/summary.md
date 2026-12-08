# EMA Hourly Continuation — DMTR/USDT P20_34

**Symbol:** DMTR/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 474 |
| net_profit_factor | 0.3862 |
| net_win_rate | 0.4114 |
| gross_profit_factor | 0.8413 |
| gross_win_rate | 0.4325 |
| sharpe_ratio | -9.0295 |
| sortino_ratio | -3.7950 |
| max_drawdown | 0.9307 |
| cagr | -0.8514 |
| net_avg_win | 29.9036 |
| net_avg_loss | -54.1114 |
| avg_hold_time_bars | 3.5717 |
| exposure | 0.1411 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
