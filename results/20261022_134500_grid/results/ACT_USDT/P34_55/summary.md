# EMA Hourly Continuation — ACT/USDT P34_55

**Symbol:** ACT/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 391 |
| net_profit_factor | 0.4740 |
| net_win_rate | 0.4220 |
| gross_profit_factor | 0.7853 |
| gross_win_rate | 0.4373 |
| sharpe_ratio | -6.2291 |
| sortino_ratio | -2.3483 |
| max_drawdown | 0.7911 |
| cagr | -0.6751 |
| net_avg_win | 42.8989 |
| net_avg_loss | -66.0828 |
| avg_hold_time_bars | 5.4808 |
| exposure | 0.1786 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
