# EMA Hourly Continuation — DENT/USDT P50_100

**Symbol:** DENT/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 534 |
| net_profit_factor | 0.3849 |
| net_win_rate | 0.3633 |
| gross_profit_factor | 0.6274 |
| gross_win_rate | 0.3670 |
| sharpe_ratio | -9.4072 |
| sortino_ratio | -4.1468 |
| max_drawdown | 0.9383 |
| cagr | -0.8665 |
| net_avg_win | 30.2060 |
| net_avg_loss | -44.7820 |
| avg_hold_time_bars | 4.9607 |
| exposure | 0.2208 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
