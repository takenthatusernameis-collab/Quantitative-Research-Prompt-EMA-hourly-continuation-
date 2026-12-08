# EMA Hourly Continuation — WELL/USDT P12_50

**Symbol:** WELL/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 483 |
| net_profit_factor | 0.5587 |
| net_win_rate | 0.4451 |
| gross_profit_factor | 0.9230 |
| gross_win_rate | 0.4638 |
| sharpe_ratio | -5.9391 |
| sortino_ratio | -2.4878 |
| max_drawdown | 0.8074 |
| cagr | -0.6975 |
| net_avg_win | 47.4409 |
| net_avg_loss | -68.1185 |
| avg_hold_time_bars | 10.0083 |
| exposure | 0.4028 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
