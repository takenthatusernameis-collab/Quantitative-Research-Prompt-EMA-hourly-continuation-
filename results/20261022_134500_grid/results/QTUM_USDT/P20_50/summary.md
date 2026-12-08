# EMA Hourly Continuation — QTUM/USDT P20_50

**Symbol:** QTUM/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 416 |
| net_profit_factor | 0.5280 |
| net_win_rate | 0.4736 |
| gross_profit_factor | 1.0183 |
| gross_win_rate | 0.4856 |
| sharpe_ratio | -6.0562 |
| sortino_ratio | -2.3571 |
| max_drawdown | 0.7975 |
| cagr | -0.6844 |
| net_avg_win | 45.0805 |
| net_avg_loss | -76.8051 |
| avg_hold_time_bars | 8.3966 |
| exposure | 0.2911 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
