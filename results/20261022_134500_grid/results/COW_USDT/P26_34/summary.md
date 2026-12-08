# EMA Hourly Continuation — COW/USDT P26_34

**Symbol:** COW/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 533 |
| net_profit_factor | 0.2513 |
| net_win_rate | 0.3846 |
| gross_profit_factor | 0.7029 |
| gross_win_rate | 0.4409 |
| sharpe_ratio | -11.0640 |
| sortino_ratio | -4.9744 |
| max_drawdown | 0.9687 |
| cagr | -0.9166 |
| net_avg_win | 15.8430 |
| net_avg_loss | -39.4024 |
| avg_hold_time_bars | 3.4916 |
| exposure | 0.1538 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
