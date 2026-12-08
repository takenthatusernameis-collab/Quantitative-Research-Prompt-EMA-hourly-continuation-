# EMA Hourly Continuation — CAT/USDT P34_100

**Symbol:** CAT/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 391 |
| net_profit_factor | 0.5084 |
| net_win_rate | 0.4373 |
| gross_profit_factor | 0.8269 |
| gross_win_rate | 0.4425 |
| sharpe_ratio | -5.9006 |
| sortino_ratio | -2.2315 |
| max_drawdown | 0.7731 |
| cagr | -0.6582 |
| net_avg_win | 46.5692 |
| net_avg_loss | -71.2045 |
| avg_hold_time_bars | 8.1611 |
| exposure | 0.2659 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
