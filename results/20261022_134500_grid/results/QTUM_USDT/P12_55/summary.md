# EMA Hourly Continuation — QTUM/USDT P12_55

**Symbol:** QTUM/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 400 |
| net_profit_factor | 0.5137 |
| net_win_rate | 0.4500 |
| gross_profit_factor | 0.8548 |
| gross_win_rate | 0.4575 |
| sharpe_ratio | -5.7252 |
| sortino_ratio | -2.1681 |
| max_drawdown | 0.7737 |
| cagr | -0.6542 |
| net_avg_win | 44.9818 |
| net_avg_loss | -71.6457 |
| avg_hold_time_bars | 13.3700 |
| exposure | 0.4457 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
