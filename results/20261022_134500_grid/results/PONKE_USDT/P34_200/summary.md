# EMA Hourly Continuation — PONKE/USDT P34_200

**Symbol:** PONKE/USDT  |  **P_fast:** 34  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 273 |
| net_profit_factor | 0.6659 |
| net_win_rate | 0.4689 |
| gross_profit_factor | 0.9438 |
| gross_win_rate | 0.4725 |
| sharpe_ratio | -3.1357 |
| sortino_ratio | -0.9753 |
| max_drawdown | 0.4980 |
| cagr | -0.3759 |
| net_avg_win | 74.5108 |
| net_avg_loss | -98.7733 |
| avg_hold_time_bars | 22.4615 |
| exposure | 0.5069 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
