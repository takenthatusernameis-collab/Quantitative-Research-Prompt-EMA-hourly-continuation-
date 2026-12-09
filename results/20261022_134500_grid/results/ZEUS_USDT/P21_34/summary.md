# EMA Hourly Continuation — ZEUS/USDT P21_34

**Symbol:** ZEUS/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 805 |
| net_profit_factor | 0.3916 |
| net_win_rate | 0.3416 |
| gross_profit_factor | 0.7552 |
| gross_win_rate | 0.3553 |
| sharpe_ratio | -14.2320 |
| sortino_ratio | -7.7806 |
| max_drawdown | 0.9954 |
| cagr | -0.9797 |
| net_avg_win | 23.2909 |
| net_avg_loss | -30.8624 |
| avg_hold_time_bars | 2.4373 |
| exposure | 0.1635 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
