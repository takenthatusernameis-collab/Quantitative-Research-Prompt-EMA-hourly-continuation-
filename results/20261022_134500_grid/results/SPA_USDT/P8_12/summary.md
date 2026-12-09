# EMA Hourly Continuation — SPA/USDT P8_12

**Symbol:** SPA/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 733 |
| net_profit_factor | 0.1459 |
| net_win_rate | 0.2838 |
| gross_profit_factor | 0.5652 |
| gross_win_rate | 0.3356 |
| sharpe_ratio | -18.1180 |
| sortino_ratio | -9.8157 |
| max_drawdown | 0.9993 |
| cagr | -0.9950 |
| net_avg_win | 8.2073 |
| net_avg_loss | -22.2859 |
| avg_hold_time_bars | 3.1351 |
| exposure | 0.1915 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
