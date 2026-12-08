# EMA Hourly Continuation — ORAI/USDT P8_89

**Symbol:** ORAI/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 531 |
| net_profit_factor | 0.7098 |
| net_win_rate | 0.4859 |
| gross_profit_factor | 0.9490 |
| gross_win_rate | 0.4859 |
| sharpe_ratio | -3.2976 |
| sortino_ratio | -1.4534 |
| max_drawdown | 0.6311 |
| cagr | -0.4960 |
| net_avg_win | 57.7215 |
| net_avg_loss | -76.8493 |
| avg_hold_time_bars | 12.2090 |
| exposure | 0.5403 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
