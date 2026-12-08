# EMA Hourly Continuation — AGI/USDT P20_21

**Symbol:** AGI/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 528 |
| net_profit_factor | 0.1390 |
| net_win_rate | 0.3371 |
| gross_profit_factor | 0.7032 |
| gross_win_rate | 0.4205 |
| sharpe_ratio | -13.5374 |
| sortino_ratio | -6.1419 |
| max_drawdown | 0.9901 |
| cagr | -0.9655 |
| net_avg_win | 8.9820 |
| net_avg_loss | -32.8552 |
| avg_hold_time_bars | 3.8352 |
| exposure | 0.1688 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
