# EMA Hourly Continuation — MAVIA/USDT P26_89

**Symbol:** MAVIA/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 433 |
| net_profit_factor | 0.5860 |
| net_win_rate | 0.4711 |
| gross_profit_factor | 0.9304 |
| gross_win_rate | 0.4850 |
| sharpe_ratio | -4.7563 |
| sortino_ratio | -1.9005 |
| max_drawdown | 0.7214 |
| cagr | -0.5960 |
| net_avg_win | 49.3421 |
| net_avg_loss | -75.0061 |
| avg_hold_time_bars | 9.4273 |
| exposure | 0.3402 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
