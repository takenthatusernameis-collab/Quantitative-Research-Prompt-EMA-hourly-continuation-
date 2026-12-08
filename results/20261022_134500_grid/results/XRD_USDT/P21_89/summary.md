# EMA Hourly Continuation — XRD/USDT P21_89

**Symbol:** XRD/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 393 |
| net_profit_factor | 0.3421 |
| net_win_rate | 0.3715 |
| gross_profit_factor | 0.5451 |
| gross_win_rate | 0.3740 |
| sharpe_ratio | -7.4793 |
| sortino_ratio | -2.7976 |
| max_drawdown | 0.8531 |
| cagr | -0.7517 |
| net_avg_win | 30.3284 |
| net_avg_loss | -52.4077 |
| avg_hold_time_bars | 13.2545 |
| exposure | 0.4341 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
