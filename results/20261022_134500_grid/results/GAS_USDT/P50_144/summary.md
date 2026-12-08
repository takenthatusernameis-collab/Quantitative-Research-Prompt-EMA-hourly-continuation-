# EMA Hourly Continuation — GAS/USDT P50_144

**Symbol:** GAS/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 273 |
| net_profit_factor | 0.5033 |
| net_win_rate | 0.4542 |
| gross_profit_factor | 0.8928 |
| gross_win_rate | 0.4652 |
| sharpe_ratio | -4.8210 |
| sortino_ratio | -1.5254 |
| max_drawdown | 0.6379 |
| cagr | -0.5210 |
| net_avg_win | 51.8993 |
| net_avg_loss | -85.8196 |
| avg_hold_time_bars | 14.2491 |
| exposure | 0.3242 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
