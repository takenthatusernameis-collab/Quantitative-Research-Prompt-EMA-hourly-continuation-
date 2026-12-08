# EMA Hourly Continuation — KAIA/USDT P21_200

**Symbol:** KAIA/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 222 |
| net_profit_factor | 0.5101 |
| net_win_rate | 0.4640 |
| gross_profit_factor | 0.9046 |
| gross_win_rate | 0.4775 |
| sharpe_ratio | -4.0636 |
| sortino_ratio | -1.1479 |
| max_drawdown | 0.5829 |
| cagr | -0.4316 |
| net_avg_win | 54.7529 |
| net_avg_loss | -92.9105 |
| avg_hold_time_bars | 36.4144 |
| exposure | 0.6682 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
