# EMA Hourly Continuation — CAT/USDT P100_200

**Symbol:** CAT/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 242 |
| net_profit_factor | 0.5012 |
| net_win_rate | 0.4339 |
| gross_profit_factor | 0.8180 |
| gross_win_rate | 0.4463 |
| sharpe_ratio | -4.4523 |
| sortino_ratio | -1.3180 |
| max_drawdown | 0.5947 |
| cagr | -0.4707 |
| net_avg_win | 55.6593 |
| net_avg_loss | -85.1179 |
| avg_hold_time_bars | 9.0372 |
| exposure | 0.1822 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
