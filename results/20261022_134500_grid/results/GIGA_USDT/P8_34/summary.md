# EMA Hourly Continuation — GIGA/USDT P8_34

**Symbol:** GIGA/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 753 |
| net_profit_factor | 0.5637 |
| net_win_rate | 0.4170 |
| gross_profit_factor | 0.8592 |
| gross_win_rate | 0.4276 |
| sharpe_ratio | -8.4813 |
| sortino_ratio | -4.4292 |
| max_drawdown | 0.9485 |
| cagr | -0.8785 |
| net_avg_win | 38.9076 |
| net_avg_loss | -49.3685 |
| avg_hold_time_bars | 5.8526 |
| exposure | 0.3642 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
