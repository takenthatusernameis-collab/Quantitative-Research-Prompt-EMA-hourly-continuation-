# EMA Hourly Continuation — ZEUS/USDT P12_34

**Symbol:** ZEUS/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 922 |
| net_profit_factor | 0.4966 |
| net_win_rate | 0.3579 |
| gross_profit_factor | 0.7963 |
| gross_win_rate | 0.3655 |
| sharpe_ratio | -13.0130 |
| sortino_ratio | -7.5254 |
| max_drawdown | 0.9936 |
| cagr | -0.9748 |
| net_avg_win | 29.7023 |
| net_avg_loss | -33.3395 |
| avg_hold_time_bars | 3.7668 |
| exposure | 0.2894 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
