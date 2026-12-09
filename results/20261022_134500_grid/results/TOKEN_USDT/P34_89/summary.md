# EMA Hourly Continuation — TOKEN/USDT P34_89

**Symbol:** TOKEN/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 383 |
| net_profit_factor | 0.4982 |
| net_win_rate | 0.4439 |
| gross_profit_factor | 0.8338 |
| gross_win_rate | 0.4517 |
| sharpe_ratio | -6.0486 |
| sortino_ratio | -2.2553 |
| max_drawdown | 0.7792 |
| cagr | -0.6680 |
| net_avg_win | 45.5095 |
| net_avg_loss | -72.9021 |
| avg_hold_time_bars | 8.0339 |
| exposure | 0.2564 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
