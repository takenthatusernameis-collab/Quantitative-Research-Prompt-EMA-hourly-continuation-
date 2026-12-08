# EMA Hourly Continuation — WELL/USDT P20_144

**Symbol:** WELL/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 243 |
| net_profit_factor | 0.6458 |
| net_win_rate | 0.4650 |
| gross_profit_factor | 0.9072 |
| gross_win_rate | 0.4650 |
| sharpe_ratio | -3.1992 |
| sortino_ratio | -0.9521 |
| max_drawdown | 0.5160 |
| cagr | -0.3656 |
| net_avg_win | 74.8504 |
| net_avg_loss | -100.7399 |
| avg_hold_time_bars | 27.2058 |
| exposure | 0.5509 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
