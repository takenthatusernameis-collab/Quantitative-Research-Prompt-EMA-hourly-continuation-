# EMA Hourly Continuation — AVAIL/USDT P20_21

**Symbol:** AVAIL/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 641 |
| net_profit_factor | 0.0966 |
| net_win_rate | 0.2590 |
| gross_profit_factor | 0.5770 |
| gross_win_rate | 0.3557 |
| sharpe_ratio | -19.3882 |
| sortino_ratio | -10.5603 |
| max_drawdown | 0.9997 |
| cagr | -0.9973 |
| net_avg_win | 6.4384 |
| net_avg_loss | -23.2963 |
| avg_hold_time_bars | 2.9251 |
| exposure | 0.1562 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
