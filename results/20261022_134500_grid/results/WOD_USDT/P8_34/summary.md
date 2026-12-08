# EMA Hourly Continuation — WOD/USDT P8_34

**Symbol:** WOD/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 668 |
| net_profit_factor | 0.3472 |
| net_win_rate | 0.4296 |
| gross_profit_factor | 0.8640 |
| gross_win_rate | 0.4536 |
| sharpe_ratio | -9.2679 |
| sortino_ratio | -4.4774 |
| max_drawdown | 0.9617 |
| cagr | -0.9058 |
| net_avg_win | 17.8046 |
| net_avg_loss | -38.6262 |
| avg_hold_time_bars | 6.1213 |
| exposure | 0.3407 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
