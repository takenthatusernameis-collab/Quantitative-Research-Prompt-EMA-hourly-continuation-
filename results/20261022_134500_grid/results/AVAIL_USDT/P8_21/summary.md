# EMA Hourly Continuation — AVAIL/USDT P8_21

**Symbol:** AVAIL/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 806 |
| net_profit_factor | 0.2050 |
| net_win_rate | 0.3263 |
| gross_profit_factor | 0.6569 |
| gross_win_rate | 0.3710 |
| sharpe_ratio | -17.0135 |
| sortino_ratio | -9.5262 |
| max_drawdown | 0.9990 |
| cagr | -0.9934 |
| net_avg_win | 9.7948 |
| net_avg_loss | -23.1415 |
| avg_hold_time_bars | 4.2581 |
| exposure | 0.2860 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
