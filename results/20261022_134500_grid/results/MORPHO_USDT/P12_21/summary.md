# EMA Hourly Continuation — MORPHO/USDT P12_21

**Symbol:** MORPHO/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 812 |
| net_profit_factor | 0.3118 |
| net_win_rate | 0.3966 |
| gross_profit_factor | 0.7527 |
| gross_win_rate | 0.4384 |
| sharpe_ratio | -13.5556 |
| sortino_ratio | -7.4787 |
| max_drawdown | 0.9947 |
| cagr | -0.9778 |
| net_avg_win | 13.9941 |
| net_avg_loss | -29.4934 |
| avg_hold_time_bars | 2.3633 |
| exposure | 0.1599 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
