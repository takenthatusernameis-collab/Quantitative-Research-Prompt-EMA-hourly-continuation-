# EMA Hourly Continuation — ACT/USDT P8_21

**Symbol:** ACT/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 654 |
| net_profit_factor | 0.4603 |
| net_win_rate | 0.4128 |
| gross_profit_factor | 0.7730 |
| gross_win_rate | 0.4235 |
| sharpe_ratio | -8.4870 |
| sortino_ratio | -4.1506 |
| max_drawdown | 0.9338 |
| cagr | -0.8601 |
| net_avg_win | 29.4517 |
| net_avg_loss | -44.9888 |
| avg_hold_time_bars | 5.1728 |
| exposure | 0.2819 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
