# EMA Hourly Continuation — NATIX/USDT P34_50

**Symbol:** NATIX/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 450 |
| net_profit_factor | 0.1776 |
| net_win_rate | 0.2756 |
| gross_profit_factor | 0.5267 |
| gross_win_rate | 0.3000 |
| sharpe_ratio | -12.8856 |
| sortino_ratio | -5.3517 |
| max_drawdown | 0.9784 |
| cagr | -0.9389 |
| net_avg_win | 17.0364 |
| net_avg_loss | -36.4883 |
| avg_hold_time_bars | 3.5800 |
| exposure | 0.1343 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
