# EMA Hourly Continuation — MORPHO/USDT P50_100

**Symbol:** MORPHO/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 369 |
| net_profit_factor | 0.3239 |
| net_win_rate | 0.3631 |
| gross_profit_factor | 0.6131 |
| gross_win_rate | 0.3821 |
| sharpe_ratio | -8.5419 |
| sortino_ratio | -3.1153 |
| max_drawdown | 0.8914 |
| cagr | -0.7972 |
| net_avg_win | 31.7387 |
| net_avg_loss | -55.8674 |
| avg_hold_time_bars | 5.9268 |
| exposure | 0.1822 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
