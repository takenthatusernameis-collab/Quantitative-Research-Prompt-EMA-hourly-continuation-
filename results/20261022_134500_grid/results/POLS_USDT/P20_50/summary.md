# EMA Hourly Continuation — POLS/USDT P20_50

**Symbol:** POLS/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 629 |
| net_profit_factor | 0.3573 |
| net_win_rate | 0.3068 |
| gross_profit_factor | 0.6417 |
| gross_win_rate | 0.3211 |
| sharpe_ratio | -12.9632 |
| sortino_ratio | -6.2596 |
| max_drawdown | 0.9852 |
| cagr | -0.9519 |
| net_avg_win | 28.3552 |
| net_avg_loss | -35.1279 |
| avg_hold_time_bars | 5.8871 |
| exposure | 0.3086 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
