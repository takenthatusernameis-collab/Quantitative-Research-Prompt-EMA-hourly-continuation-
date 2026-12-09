# EMA Hourly Continuation — SD/USDT P20_100

**Symbol:** SD/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 384 |
| net_profit_factor | 0.4512 |
| net_win_rate | 0.4089 |
| gross_profit_factor | 0.6961 |
| gross_win_rate | 0.4219 |
| sharpe_ratio | -6.0495 |
| sortino_ratio | -2.2348 |
| max_drawdown | 0.7830 |
| cagr | -0.6598 |
| net_avg_win | 40.5425 |
| net_avg_loss | -62.1525 |
| avg_hold_time_bars | 12.2266 |
| exposure | 0.3881 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
