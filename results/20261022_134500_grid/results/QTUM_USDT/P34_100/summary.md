# EMA Hourly Continuation — QTUM/USDT P34_100

**Symbol:** QTUM/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 296 |
| net_profit_factor | 0.5371 |
| net_win_rate | 0.4561 |
| gross_profit_factor | 0.9110 |
| gross_win_rate | 0.4662 |
| sharpe_ratio | -4.6652 |
| sortino_ratio | -1.5361 |
| max_drawdown | 0.6454 |
| cagr | -0.5224 |
| net_avg_win | 54.7179 |
| net_avg_loss | -85.4188 |
| avg_hold_time_bars | 14.4426 |
| exposure | 0.3563 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
