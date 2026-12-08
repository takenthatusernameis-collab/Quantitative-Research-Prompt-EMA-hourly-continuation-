# EMA Hourly Continuation — ORAI/USDT P34_55

**Symbol:** ORAI/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 511 |
| net_profit_factor | 0.4572 |
| net_win_rate | 0.4110 |
| gross_profit_factor | 0.8120 |
| gross_win_rate | 0.4188 |
| sharpe_ratio | -7.8581 |
| sortino_ratio | -3.3846 |
| max_drawdown | 0.8982 |
| cagr | -0.8079 |
| net_avg_win | 35.9170 |
| net_avg_loss | -54.8122 |
| avg_hold_time_bars | 3.5930 |
| exposure | 0.1530 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
