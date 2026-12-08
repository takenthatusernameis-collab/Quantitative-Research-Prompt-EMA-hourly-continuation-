# EMA Hourly Continuation — CVC/USDT P144_200

**Symbol:** CVC/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 176 |
| net_profit_factor | 0.4324 |
| net_win_rate | 0.4489 |
| gross_profit_factor | 0.8641 |
| gross_win_rate | 0.4716 |
| sharpe_ratio | -4.2336 |
| sortino_ratio | -1.0785 |
| max_drawdown | 0.5293 |
| cagr | -0.4114 |
| net_avg_win | 49.7759 |
| net_avg_loss | -93.7479 |
| avg_hold_time_bars | 10.4432 |
| exposure | 0.1532 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
