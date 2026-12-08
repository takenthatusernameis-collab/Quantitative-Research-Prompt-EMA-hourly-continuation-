# EMA Hourly Continuation — MBL/USDT P20_55

**Symbol:** MBL/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 569 |
| net_profit_factor | 0.1769 |
| net_win_rate | 0.3445 |
| gross_profit_factor | 0.4660 |
| gross_win_rate | 0.3673 |
| sharpe_ratio | -12.4505 |
| sortino_ratio | -5.7595 |
| max_drawdown | 0.9818 |
| cagr | -0.9446 |
| net_avg_win | 10.7603 |
| net_avg_loss | -31.9708 |
| avg_hold_time_bars | 7.4341 |
| exposure | 0.3496 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
