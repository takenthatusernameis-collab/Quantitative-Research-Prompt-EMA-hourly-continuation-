# EMA Hourly Continuation — ELA/USDT P20_21

**Symbol:** ELA/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 704 |
| net_profit_factor | 0.1453 |
| net_win_rate | 0.2415 |
| gross_profit_factor | 0.5024 |
| gross_win_rate | 0.3295 |
| sharpe_ratio | -19.3678 |
| sortino_ratio | -10.5248 |
| max_drawdown | 0.9997 |
| cagr | -0.9972 |
| net_avg_win | 9.9944 |
| net_avg_loss | -21.9024 |
| avg_hold_time_bars | 2.6364 |
| exposure | 0.1547 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
