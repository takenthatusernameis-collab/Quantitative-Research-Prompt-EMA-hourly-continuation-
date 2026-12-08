# EMA Hourly Continuation — MAV/USDT P8_89

**Symbol:** MAV/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 378 |
| net_profit_factor | 0.5761 |
| net_win_rate | 0.4259 |
| gross_profit_factor | 0.8396 |
| gross_win_rate | 0.4365 |
| sharpe_ratio | -5.0633 |
| sortino_ratio | -1.8597 |
| max_drawdown | 0.7060 |
| cagr | -0.5873 |
| net_avg_win | 59.5307 |
| net_avg_loss | -76.6737 |
| avg_hold_time_bars | 17.9471 |
| exposure | 0.5608 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
