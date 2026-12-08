# EMA Hourly Continuation — BAN/USDT P21_100

**Symbol:** BAN/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 390 |
| net_profit_factor | 0.4966 |
| net_win_rate | 0.4385 |
| gross_profit_factor | 0.8940 |
| gross_win_rate | 0.4667 |
| sharpe_ratio | -5.9721 |
| sortino_ratio | -2.2135 |
| max_drawdown | 0.8001 |
| cagr | -0.6663 |
| net_avg_win | 44.8602 |
| net_avg_loss | -70.5347 |
| avg_hold_time_bars | 13.5462 |
| exposure | 0.4402 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
