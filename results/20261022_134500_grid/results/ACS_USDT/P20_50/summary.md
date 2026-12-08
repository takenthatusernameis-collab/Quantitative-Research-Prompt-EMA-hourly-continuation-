# EMA Hourly Continuation — ACS/USDT P20_50

**Symbol:** ACS/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 650 |
| net_profit_factor | 0.2572 |
| net_win_rate | 0.3246 |
| gross_profit_factor | 0.5488 |
| gross_win_rate | 0.3492 |
| sharpe_ratio | -13.4401 |
| sortino_ratio | -6.5751 |
| max_drawdown | 0.9902 |
| cagr | -0.9639 |
| net_avg_win | 16.2398 |
| net_avg_loss | -30.3523 |
| avg_hold_time_bars | 5.7092 |
| exposure | 0.3067 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
