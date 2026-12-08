# EMA Hourly Continuation — GOAT/USDT P144_200

**Symbol:** GOAT/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 227 |
| net_profit_factor | 0.3638 |
| net_win_rate | 0.4405 |
| gross_profit_factor | 0.7601 |
| gross_win_rate | 0.4537 |
| sharpe_ratio | -5.4517 |
| sortino_ratio | -1.5508 |
| max_drawdown | 0.6840 |
| cagr | -0.5477 |
| net_avg_win | 38.0673 |
| net_avg_loss | -82.3941 |
| avg_hold_time_bars | 4.5330 |
| exposure | 0.0850 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
