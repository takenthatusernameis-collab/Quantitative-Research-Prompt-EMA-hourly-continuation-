# EMA Hourly Continuation — PEAQ/USDT P20_100

**Symbol:** PEAQ/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 366 |
| net_profit_factor | 0.5879 |
| net_win_rate | 0.4727 |
| gross_profit_factor | 0.8577 |
| gross_win_rate | 0.4781 |
| sharpe_ratio | -3.7861 |
| sortino_ratio | -1.3664 |
| max_drawdown | 0.6109 |
| cagr | -0.4876 |
| net_avg_win | 49.4615 |
| net_avg_loss | -75.4133 |
| avg_hold_time_bars | 13.0710 |
| exposure | 0.3987 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
