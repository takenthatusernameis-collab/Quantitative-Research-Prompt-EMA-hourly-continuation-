# EMA Hourly Continuation — POLS/USDT P26_89

**Symbol:** POLS/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 524 |
| net_profit_factor | 0.3859 |
| net_win_rate | 0.3626 |
| gross_profit_factor | 0.6594 |
| gross_win_rate | 0.3740 |
| sharpe_ratio | -9.5758 |
| sortino_ratio | -4.1603 |
| max_drawdown | 0.9407 |
| cagr | -0.8687 |
| net_avg_win | 31.0180 |
| net_avg_loss | -45.7288 |
| avg_hold_time_bars | 8.0153 |
| exposure | 0.3500 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
