# EMA Hourly Continuation — LUMIA/USDT P50_55

**Symbol:** LUMIA/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 368 |
| net_profit_factor | 0.3025 |
| net_win_rate | 0.3940 |
| gross_profit_factor | 0.7807 |
| gross_win_rate | 0.4538 |
| sharpe_ratio | -8.6312 |
| sortino_ratio | -3.1965 |
| max_drawdown | 0.8987 |
| cagr | -0.8059 |
| net_avg_win | 26.7987 |
| net_avg_loss | -57.6092 |
| avg_hold_time_bars | 8.5543 |
| exposure | 0.2602 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
