# EMA Hourly Continuation — ORAI/USDT P21_100

**Symbol:** ORAI/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 413 |
| net_profit_factor | 0.7003 |
| net_win_rate | 0.4794 |
| gross_profit_factor | 0.9698 |
| gross_win_rate | 0.4843 |
| sharpe_ratio | -3.2064 |
| sortino_ratio | -1.2450 |
| max_drawdown | 0.5610 |
| cagr | -0.4438 |
| net_avg_win | 65.1892 |
| net_avg_loss | -85.7231 |
| avg_hold_time_bars | 10.9709 |
| exposure | 0.3776 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
