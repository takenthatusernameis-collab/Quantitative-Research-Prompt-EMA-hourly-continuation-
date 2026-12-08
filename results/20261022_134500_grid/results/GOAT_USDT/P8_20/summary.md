# EMA Hourly Continuation — GOAT/USDT P8_20

**Symbol:** GOAT/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 888 |
| net_profit_factor | 0.3707 |
| net_win_rate | 0.4234 |
| gross_profit_factor | 0.7532 |
| gross_win_rate | 0.4459 |
| sharpe_ratio | -11.8903 |
| sortino_ratio | -6.7787 |
| max_drawdown | 0.9907 |
| cagr | -0.9653 |
| net_avg_win | 15.5147 |
| net_avg_loss | -30.7369 |
| avg_hold_time_bars | 3.4043 |
| exposure | 0.2499 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
