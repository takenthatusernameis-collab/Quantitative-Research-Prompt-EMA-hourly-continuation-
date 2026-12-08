# EMA Hourly Continuation — AGI/USDT P8_200

**Symbol:** AGI/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 219 |
| net_profit_factor | 0.7931 |
| net_win_rate | 0.5023 |
| gross_profit_factor | 1.0777 |
| gross_win_rate | 0.5205 |
| sharpe_ratio | -1.3438 |
| sortino_ratio | -0.3848 |
| max_drawdown | 0.2397 |
| cagr | -0.1633 |
| net_avg_win | 75.5007 |
| net_avg_loss | -96.0731 |
| avg_hold_time_bars | 41.5388 |
| exposure | 0.7581 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
