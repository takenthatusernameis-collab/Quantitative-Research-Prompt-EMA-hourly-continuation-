# EMA Hourly Continuation — LYX/USDT P8_144

**Symbol:** LYX/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 419 |
| net_profit_factor | 0.6357 |
| net_win_rate | 0.4439 |
| gross_profit_factor | 0.8435 |
| gross_win_rate | 0.4487 |
| sharpe_ratio | -4.3209 |
| sortino_ratio | -1.6773 |
| max_drawdown | 0.6899 |
| cagr | -0.5517 |
| net_avg_win | 62.5460 |
| net_avg_loss | -78.5451 |
| avg_hold_time_bars | 19.6181 |
| exposure | 0.6850 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
