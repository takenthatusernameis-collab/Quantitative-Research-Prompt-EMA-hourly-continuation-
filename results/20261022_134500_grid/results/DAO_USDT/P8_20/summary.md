# EMA Hourly Continuation — DAO/USDT P8_20

**Symbol:** DAO/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1161 |
| net_profit_factor | 0.1727 |
| net_win_rate | 0.2730 |
| gross_profit_factor | 0.4050 |
| gross_win_rate | 0.2980 |
| sharpe_ratio | -22.0897 |
| sortino_ratio | -14.7533 |
| max_drawdown | 1.0000 |
| cagr | -0.9995 |
| net_avg_win | 6.5844 |
| net_avg_loss | -14.3210 |
| avg_hold_time_bars | 3.0999 |
| exposure | 0.2999 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
