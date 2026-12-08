# EMA Hourly Continuation — TOSHI/USDT P21_26

**Symbol:** TOSHI/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 699 |
| net_profit_factor | 0.2459 |
| net_win_rate | 0.3562 |
| gross_profit_factor | 0.6469 |
| gross_win_rate | 0.4149 |
| sharpe_ratio | -14.8646 |
| sortino_ratio | -7.6981 |
| max_drawdown | 0.9967 |
| cagr | -0.9840 |
| net_avg_win | 13.0542 |
| net_avg_loss | -29.3722 |
| avg_hold_time_bars | 2.1202 |
| exposure | 0.1225 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
