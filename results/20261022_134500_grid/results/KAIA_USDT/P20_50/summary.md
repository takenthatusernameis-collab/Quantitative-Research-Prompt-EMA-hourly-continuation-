# EMA Hourly Continuation — KAIA/USDT P20_50

**Symbol:** KAIA/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 543 |
| net_profit_factor | 0.4055 |
| net_win_rate | 0.4420 |
| gross_profit_factor | 0.9920 |
| gross_win_rate | 0.4733 |
| sharpe_ratio | -8.7631 |
| sortino_ratio | -3.8702 |
| max_drawdown | 0.9377 |
| cagr | -0.8612 |
| net_avg_win | 26.5622 |
| net_avg_loss | -51.8840 |
| avg_hold_time_bars | 5.3702 |
| exposure | 0.2410 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
