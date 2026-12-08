# EMA Hourly Continuation — SUPRA/USDT P26_55

**Symbol:** SUPRA/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 601 |
| net_profit_factor | 0.5051 |
| net_win_rate | 0.4176 |
| gross_profit_factor | 0.7927 |
| gross_win_rate | 0.4176 |
| sharpe_ratio | -8.0620 |
| sortino_ratio | -3.7636 |
| max_drawdown | 0.9221 |
| cagr | -0.8400 |
| net_avg_win | 37.3598 |
| net_avg_loss | -53.0414 |
| avg_hold_time_bars | 3.1780 |
| exposure | 0.1592 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
