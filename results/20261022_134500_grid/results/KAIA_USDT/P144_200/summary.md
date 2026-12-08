# EMA Hourly Continuation — KAIA/USDT P144_200

**Symbol:** KAIA/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 243 |
| net_profit_factor | 0.3203 |
| net_win_rate | 0.4198 |
| gross_profit_factor | 0.8557 |
| gross_win_rate | 0.4733 |
| sharpe_ratio | -6.3888 |
| sortino_ratio | -1.9478 |
| max_drawdown | 0.7316 |
| cagr | -0.6083 |
| net_avg_win | 33.5439 |
| net_avg_loss | -75.7479 |
| avg_hold_time_bars | 4.8272 |
| exposure | 0.0970 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
