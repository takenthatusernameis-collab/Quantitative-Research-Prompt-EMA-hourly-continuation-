# EMA Hourly Continuation — XRD/USDT P21_34

**Symbol:** XRD/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 597 |
| net_profit_factor | 0.2869 |
| net_win_rate | 0.3400 |
| gross_profit_factor | 0.6165 |
| gross_win_rate | 0.3534 |
| sharpe_ratio | -12.7597 |
| sortino_ratio | -5.9940 |
| max_drawdown | 0.9855 |
| cagr | -0.9546 |
| net_avg_win | 19.5322 |
| net_avg_loss | -35.0771 |
| avg_hold_time_bars | 4.2111 |
| exposure | 0.2095 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
