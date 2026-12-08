# EMA Hourly Continuation — NAKA/USDT P20_200

**Symbol:** NAKA/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 171 |
| net_profit_factor | 0.7602 |
| net_win_rate | 0.5029 |
| gross_profit_factor | 1.0208 |
| gross_win_rate | 0.5029 |
| sharpe_ratio | -1.6016 |
| sortino_ratio | -0.4020 |
| max_drawdown | 0.3110 |
| cagr | -0.1709 |
| net_avg_win | 83.4320 |
| net_avg_loss | -111.0461 |
| avg_hold_time_bars | 48.2924 |
| exposure | 0.6882 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
