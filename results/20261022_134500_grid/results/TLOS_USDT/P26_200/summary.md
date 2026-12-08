# EMA Hourly Continuation — TLOS/USDT P26_200

**Symbol:** TLOS/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 134 |
| net_profit_factor | 0.8923 |
| net_win_rate | 0.5522 |
| gross_profit_factor | 1.2760 |
| gross_win_rate | 0.5672 |
| sharpe_ratio | -0.5209 |
| sortino_ratio | -0.1139 |
| max_drawdown | 0.1499 |
| cagr | -0.0577 |
| net_avg_win | 87.5299 |
| net_avg_loss | -120.9778 |
| avg_hold_time_bars | 53.1567 |
| exposure | 0.5936 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
