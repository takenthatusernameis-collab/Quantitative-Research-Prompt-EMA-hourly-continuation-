# EMA Hourly Continuation — XRD/USDT P26_89

**Symbol:** XRD/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 374 |
| net_profit_factor | 0.3331 |
| net_win_rate | 0.3770 |
| gross_profit_factor | 0.5537 |
| gross_win_rate | 0.3824 |
| sharpe_ratio | -7.2854 |
| sortino_ratio | -2.6340 |
| max_drawdown | 0.8444 |
| cagr | -0.7397 |
| net_avg_win | 29.8208 |
| net_avg_loss | -54.1734 |
| avg_hold_time_bars | 11.5080 |
| exposure | 0.3587 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
