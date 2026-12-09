# EMA Hourly Continuation — TOKEN/USDT P20_26

**Symbol:** TOKEN/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 644 |
| net_profit_factor | 0.2636 |
| net_win_rate | 0.3649 |
| gross_profit_factor | 0.7304 |
| gross_win_rate | 0.4208 |
| sharpe_ratio | -13.8369 |
| sortino_ratio | -6.9016 |
| max_drawdown | 0.9929 |
| cagr | -0.9731 |
| net_avg_win | 15.1253 |
| net_avg_loss | -32.9673 |
| avg_hold_time_bars | 2.3339 |
| exposure | 0.1253 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
