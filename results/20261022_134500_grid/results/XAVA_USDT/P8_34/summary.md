# EMA Hourly Continuation — XAVA/USDT P8_34

**Symbol:** XAVA/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 598 |
| net_profit_factor | 0.2045 |
| net_win_rate | 0.3244 |
| gross_profit_factor | 0.6487 |
| gross_win_rate | 0.3696 |
| sharpe_ratio | -14.5710 |
| sortino_ratio | -6.9861 |
| max_drawdown | 0.9947 |
| cagr | -0.9781 |
| net_avg_win | 13.1790 |
| net_avg_loss | -30.9489 |
| avg_hold_time_bars | 7.9532 |
| exposure | 0.3963 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
