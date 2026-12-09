# EMA Hourly Continuation — TT/USDT P20_34

**Symbol:** TT/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1354 |
| net_profit_factor | 0.1983 |
| net_win_rate | 0.2585 |
| gross_profit_factor | 0.5516 |
| gross_win_rate | 0.2917 |
| sharpe_ratio | -17.4203 |
| sortino_ratio | -9.2664 |
| max_drawdown | 1.0000 |
| cagr | -0.9905 |
| net_avg_win | 7.0687 |
| net_avg_loss | -12.4243 |
| avg_hold_time_bars | 3.8826 |
| exposure | 0.2379 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
