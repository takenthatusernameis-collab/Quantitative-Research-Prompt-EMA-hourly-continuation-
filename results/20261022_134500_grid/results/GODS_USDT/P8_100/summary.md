# EMA Hourly Continuation — GODS/USDT P8_100

**Symbol:** GODS/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 376 |
| net_profit_factor | 0.5211 |
| net_win_rate | 0.4441 |
| gross_profit_factor | 0.7990 |
| gross_win_rate | 0.4628 |
| sharpe_ratio | -4.8425 |
| sortino_ratio | -1.7820 |
| max_drawdown | 0.6986 |
| cagr | -0.5760 |
| net_avg_win | 45.0435 |
| net_avg_loss | -69.0666 |
| avg_hold_time_bars | 18.4787 |
| exposure | 0.5790 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
