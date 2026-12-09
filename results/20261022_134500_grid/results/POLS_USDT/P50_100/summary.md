# EMA Hourly Continuation — POLS/USDT P50_100

**Symbol:** POLS/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 469 |
| net_profit_factor | 0.3232 |
| net_win_rate | 0.3326 |
| gross_profit_factor | 0.5914 |
| gross_win_rate | 0.3454 |
| sharpe_ratio | -10.5654 |
| sortino_ratio | -4.3775 |
| max_drawdown | 0.9503 |
| cagr | -0.8860 |
| net_avg_win | 29.0439 |
| net_avg_loss | -44.7929 |
| avg_hold_time_bars | 5.9190 |
| exposure | 0.2313 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
