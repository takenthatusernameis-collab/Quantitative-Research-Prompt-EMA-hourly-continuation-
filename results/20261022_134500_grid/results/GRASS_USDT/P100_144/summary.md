# EMA Hourly Continuation — GRASS/USDT P100_144

**Symbol:** GRASS/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 279 |
| net_profit_factor | 0.4795 |
| net_win_rate | 0.4301 |
| gross_profit_factor | 0.7947 |
| gross_win_rate | 0.4373 |
| sharpe_ratio | -5.1231 |
| sortino_ratio | -1.6429 |
| max_drawdown | 0.6599 |
| cagr | -0.5426 |
| net_avg_win | 50.4740 |
| net_avg_loss | -79.4411 |
| avg_hold_time_bars | 3.9642 |
| exposure | 0.0922 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
