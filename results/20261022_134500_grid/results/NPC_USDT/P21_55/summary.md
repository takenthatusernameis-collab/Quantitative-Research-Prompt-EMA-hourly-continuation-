# EMA Hourly Continuation — NPC/USDT P21_55

**Symbol:** NPC/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 474 |
| net_profit_factor | 0.5906 |
| net_win_rate | 0.4684 |
| gross_profit_factor | 0.8968 |
| gross_win_rate | 0.4747 |
| sharpe_ratio | -4.8783 |
| sortino_ratio | -2.0197 |
| max_drawdown | 0.7430 |
| cagr | -0.6240 |
| net_avg_win | 47.9722 |
| net_avg_loss | -71.5517 |
| avg_hold_time_bars | 5.0696 |
| exposure | 0.2003 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
