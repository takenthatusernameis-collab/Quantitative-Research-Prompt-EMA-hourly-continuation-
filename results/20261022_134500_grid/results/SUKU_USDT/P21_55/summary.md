# EMA Hourly Continuation — SUKU/USDT P21_55

**Symbol:** SUKU/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 821 |
| net_profit_factor | 0.4828 |
| net_win_rate | 0.4093 |
| gross_profit_factor | 0.8928 |
| gross_win_rate | 0.4312 |
| sharpe_ratio | -7.4669 |
| sortino_ratio | -3.0164 |
| max_drawdown | 0.9754 |
| cagr | -0.7692 |
| net_avg_win | 27.0842 |
| net_avg_loss | -38.8630 |
| avg_hold_time_bars | 6.8502 |
| exposure | 0.2556 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
