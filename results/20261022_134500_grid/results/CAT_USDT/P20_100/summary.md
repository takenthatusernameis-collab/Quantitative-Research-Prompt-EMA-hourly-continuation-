# EMA Hourly Continuation — CAT/USDT P20_100

**Symbol:** CAT/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 429 |
| net_profit_factor | 0.5058 |
| net_win_rate | 0.4219 |
| gross_profit_factor | 0.7614 |
| gross_win_rate | 0.4266 |
| sharpe_ratio | -6.1024 |
| sortino_ratio | -2.4237 |
| max_drawdown | 0.7919 |
| cagr | -0.6799 |
| net_avg_win | 44.6663 |
| net_avg_loss | -64.4526 |
| avg_hold_time_bars | 11.3333 |
| exposure | 0.4052 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
