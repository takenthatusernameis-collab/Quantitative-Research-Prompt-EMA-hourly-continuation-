# EMA Hourly Continuation — SUPRA/USDT P8_50

**Symbol:** SUPRA/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 847 |
| net_profit_factor | 0.6344 |
| net_win_rate | 0.4309 |
| gross_profit_factor | 0.8966 |
| gross_win_rate | 0.4333 |
| sharpe_ratio | -7.7855 |
| sortino_ratio | -4.2866 |
| max_drawdown | 0.9454 |
| cagr | -0.8729 |
| net_avg_win | 44.7208 |
| net_avg_loss | -53.3819 |
| avg_hold_time_bars | 5.2361 |
| exposure | 0.3696 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
