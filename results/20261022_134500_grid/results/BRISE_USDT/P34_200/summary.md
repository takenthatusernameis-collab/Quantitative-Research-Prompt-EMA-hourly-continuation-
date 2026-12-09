# EMA Hourly Continuation — BRISE/USDT P34_200

**Symbol:** BRISE/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 347 |
| net_profit_factor | 0.3471 |
| net_win_rate | 0.3170 |
| gross_profit_factor | 0.4864 |
| gross_win_rate | 0.3170 |
| sharpe_ratio | -8.1634 |
| sortino_ratio | -2.9138 |
| max_drawdown | 0.8528 |
| cagr | -0.7461 |
| net_avg_win | 40.9445 |
| net_avg_loss | -54.7436 |
| avg_hold_time_bars | 15.4467 |
| exposure | 0.4467 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
