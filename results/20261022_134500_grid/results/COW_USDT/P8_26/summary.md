# EMA Hourly Continuation — COW/USDT P8_26

**Symbol:** COW/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 717 |
| net_profit_factor | 0.4219 |
| net_win_rate | 0.4338 |
| gross_profit_factor | 0.8316 |
| gross_win_rate | 0.4533 |
| sharpe_ratio | -9.1320 |
| sortino_ratio | -4.6478 |
| max_drawdown | 0.9581 |
| cagr | -0.8965 |
| net_avg_win | 22.4453 |
| net_avg_loss | -40.7491 |
| avg_hold_time_bars | 5.7699 |
| exposure | 0.3420 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
