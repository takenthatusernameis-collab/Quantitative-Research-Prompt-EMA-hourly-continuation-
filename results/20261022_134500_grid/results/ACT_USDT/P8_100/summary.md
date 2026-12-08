# EMA Hourly Continuation — ACT/USDT P8_100

**Symbol:** ACT/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 295 |
| net_profit_factor | 0.6570 |
| net_win_rate | 0.4576 |
| gross_profit_factor | 0.8520 |
| gross_win_rate | 0.4576 |
| sharpe_ratio | -3.1418 |
| sortino_ratio | -1.0264 |
| max_drawdown | 0.5127 |
| cagr | -0.3848 |
| net_avg_win | 68.9669 |
| net_avg_loss | -88.5659 |
| avg_hold_time_bars | 26.7356 |
| exposure | 0.6573 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
