# EMA Hourly Continuation — QTUM/USDT P8_50

**Symbol:** QTUM/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 439 |
| net_profit_factor | 0.5150 |
| net_win_rate | 0.4533 |
| gross_profit_factor | 0.8778 |
| gross_win_rate | 0.4624 |
| sharpe_ratio | -6.0470 |
| sortino_ratio | -2.3971 |
| max_drawdown | 0.8026 |
| cagr | -0.6930 |
| net_avg_win | 42.7687 |
| net_avg_loss | -68.8616 |
| avg_hold_time_bars | 14.0137 |
| exposure | 0.5127 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
