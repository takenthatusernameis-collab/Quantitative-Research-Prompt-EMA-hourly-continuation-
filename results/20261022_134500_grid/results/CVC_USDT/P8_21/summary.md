# EMA Hourly Continuation — CVC/USDT P8_21

**Symbol:** CVC/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 589 |
| net_profit_factor | 0.4421 |
| net_win_rate | 0.4516 |
| gross_profit_factor | 0.9084 |
| gross_win_rate | 0.4686 |
| sharpe_ratio | -8.3005 |
| sortino_ratio | -3.8723 |
| max_drawdown | 0.9293 |
| cagr | -0.8495 |
| net_avg_win | 27.5666 |
| net_avg_loss | -51.3488 |
| avg_hold_time_bars | 5.9049 |
| exposure | 0.2898 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
