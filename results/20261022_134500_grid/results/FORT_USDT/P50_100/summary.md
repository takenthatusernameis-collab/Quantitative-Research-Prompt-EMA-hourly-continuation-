# EMA Hourly Continuation — FORT/USDT P50_100

**Symbol:** FORT/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 355 |
| net_profit_factor | 0.3976 |
| net_win_rate | 0.3887 |
| gross_profit_factor | 0.7071 |
| gross_win_rate | 0.3972 |
| sharpe_ratio | -7.1049 |
| sortino_ratio | -2.5549 |
| max_drawdown | 0.8162 |
| cagr | -0.7068 |
| net_avg_win | 39.0344 |
| net_avg_loss | -62.4387 |
| avg_hold_time_bars | 7.8761 |
| exposure | 0.2311 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
