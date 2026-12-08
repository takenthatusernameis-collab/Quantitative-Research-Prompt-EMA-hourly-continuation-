# EMA Hourly Continuation — MAVIA/USDT P34_50

**Symbol:** MAVIA/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 574 |
| net_profit_factor | 0.3635 |
| net_win_rate | 0.4077 |
| gross_profit_factor | 0.7782 |
| gross_win_rate | 0.4268 |
| sharpe_ratio | -10.4199 |
| sortino_ratio | -4.8188 |
| max_drawdown | 0.9645 |
| cagr | -0.9117 |
| net_avg_win | 23.5281 |
| net_avg_loss | -44.5454 |
| avg_hold_time_bars | 3.3084 |
| exposure | 0.1583 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
