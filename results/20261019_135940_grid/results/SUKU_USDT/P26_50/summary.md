# EMA Hourly Continuation — SUKU/USDT P26_50

**Symbol:** SUKU/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 839 |
| net_profit_factor | 0.4127 |
| net_win_rate | 0.4029 |
| gross_profit_factor | 0.8747 |
| gross_win_rate | 0.4219 |
| sharpe_ratio | -8.5634 |
| sortino_ratio | -3.5238 |
| max_drawdown | 0.9874 |
| cagr | -0.8227 |
| net_avg_win | 20.5198 |
| net_avg_loss | -33.5446 |
| avg_hold_time_bars | 4.9487 |
| exposure | 0.1887 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
