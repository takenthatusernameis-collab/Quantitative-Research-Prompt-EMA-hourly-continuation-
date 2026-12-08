# EMA Hourly Continuation — ORAI/USDT P12_26

**Symbol:** ORAI/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 784 |
| net_profit_factor | 0.4940 |
| net_win_rate | 0.4324 |
| gross_profit_factor | 0.9150 |
| gross_win_rate | 0.4452 |
| sharpe_ratio | -9.3863 |
| sortino_ratio | -4.9673 |
| max_drawdown | 0.9679 |
| cagr | -0.9184 |
| net_avg_win | 27.8663 |
| net_avg_loss | -42.9747 |
| avg_hold_time_bars | 3.1505 |
| exposure | 0.2058 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
