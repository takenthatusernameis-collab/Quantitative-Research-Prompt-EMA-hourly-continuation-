# EMA Hourly Continuation — MAPO/USDT P50_100

**Symbol:** MAPO/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 293 |
| net_profit_factor | 0.2322 |
| net_win_rate | 0.3242 |
| gross_profit_factor | 0.5872 |
| gross_win_rate | 0.3379 |
| sharpe_ratio | -9.8854 |
| sortino_ratio | -3.3170 |
| max_drawdown | 0.9105 |
| cagr | -0.8258 |
| net_avg_win | 28.9251 |
| net_avg_loss | -59.7723 |
| avg_hold_time_bars | 7.5768 |
| exposure | 0.1850 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
