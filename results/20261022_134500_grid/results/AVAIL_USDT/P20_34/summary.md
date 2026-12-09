# EMA Hourly Continuation — AVAIL/USDT P20_34

**Symbol:** AVAIL/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 607 |
| net_profit_factor | 0.2704 |
| net_win_rate | 0.3723 |
| gross_profit_factor | 0.7182 |
| gross_win_rate | 0.4267 |
| sharpe_ratio | -12.6835 |
| sortino_ratio | -6.0658 |
| max_drawdown | 0.9868 |
| cagr | -0.9575 |
| net_avg_win | 16.1830 |
| net_avg_loss | -35.4991 |
| avg_hold_time_bars | 4.0577 |
| exposure | 0.2052 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
