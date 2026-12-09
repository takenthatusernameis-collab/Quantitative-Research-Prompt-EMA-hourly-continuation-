# EMA Hourly Continuation — AVAIL/USDT P20_26

**Symbol:** AVAIL/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 632 |
| net_profit_factor | 0.1669 |
| net_win_rate | 0.3117 |
| gross_profit_factor | 0.6763 |
| gross_win_rate | 0.3892 |
| sharpe_ratio | -16.4655 |
| sortino_ratio | -8.3798 |
| max_drawdown | 0.9981 |
| cagr | -0.9897 |
| net_avg_win | 10.1466 |
| net_avg_loss | -27.5400 |
| avg_hold_time_bars | 3.3528 |
| exposure | 0.1766 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
