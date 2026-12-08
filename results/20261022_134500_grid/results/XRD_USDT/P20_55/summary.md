# EMA Hourly Continuation — XRD/USDT P20_55

**Symbol:** XRD/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 487 |
| net_profit_factor | 0.3775 |
| net_win_rate | 0.3840 |
| gross_profit_factor | 0.6446 |
| gross_win_rate | 0.3901 |
| sharpe_ratio | -8.7737 |
| sortino_ratio | -3.6601 |
| max_drawdown | 0.9243 |
| cagr | -0.8439 |
| net_avg_win | 29.8816 |
| net_avg_loss | -49.3405 |
| avg_hold_time_bars | 7.9959 |
| exposure | 0.3245 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
