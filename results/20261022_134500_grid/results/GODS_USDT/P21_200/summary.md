# EMA Hourly Continuation — GODS/USDT P21_200

**Symbol:** GODS/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 217 |
| net_profit_factor | 0.7398 |
| net_win_rate | 0.5161 |
| gross_profit_factor | 1.0598 |
| gross_win_rate | 0.5161 |
| sharpe_ratio | -1.8114 |
| sortino_ratio | -0.5107 |
| max_drawdown | 0.2807 |
| cagr | -0.2138 |
| net_avg_win | 71.2653 |
| net_avg_loss | -102.7460 |
| avg_hold_time_bars | 30.1429 |
| exposure | 0.5451 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
