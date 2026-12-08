# EMA Hourly Continuation — GIGA/USDT P50_200

**Symbol:** GIGA/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 222 |
| net_profit_factor | 0.6388 |
| net_win_rate | 0.4459 |
| gross_profit_factor | 0.8278 |
| gross_win_rate | 0.4459 |
| sharpe_ratio | -2.9381 |
| sortino_ratio | -0.8367 |
| max_drawdown | 0.4432 |
| cagr | -0.3204 |
| net_avg_win | 73.8637 |
| net_avg_loss | -93.0608 |
| avg_hold_time_bars | 21.5450 |
| exposure | 0.3953 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
