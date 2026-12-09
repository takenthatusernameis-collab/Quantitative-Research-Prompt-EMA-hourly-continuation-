# EMA Hourly Continuation — WILD/USDT P20_55

**Symbol:** WILD/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 490 |
| net_profit_factor | 0.5409 |
| net_win_rate | 0.4224 |
| gross_profit_factor | 0.8518 |
| gross_win_rate | 0.4306 |
| sharpe_ratio | -6.5784 |
| sortino_ratio | -2.7576 |
| max_drawdown | 0.8419 |
| cagr | -0.7345 |
| net_avg_win | 47.6731 |
| net_avg_loss | -64.4616 |
| avg_hold_time_bars | 6.5082 |
| exposure | 0.2657 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
