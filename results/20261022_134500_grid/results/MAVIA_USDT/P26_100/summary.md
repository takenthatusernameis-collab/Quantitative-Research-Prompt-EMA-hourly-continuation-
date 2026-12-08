# EMA Hourly Continuation — MAVIA/USDT P26_100

**Symbol:** MAVIA/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 418 |
| net_profit_factor | 0.5151 |
| net_win_rate | 0.4498 |
| gross_profit_factor | 0.8225 |
| gross_win_rate | 0.4593 |
| sharpe_ratio | -5.5079 |
| sortino_ratio | -2.1427 |
| max_drawdown | 0.7662 |
| cagr | -0.6493 |
| net_avg_win | 43.0587 |
| net_avg_loss | -68.3228 |
| avg_hold_time_bars | 10.4545 |
| exposure | 0.3642 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
