# EMA Hourly Continuation — ORDER/USDT P26_100

**Symbol:** ORDER/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 348 |
| net_profit_factor | 0.6387 |
| net_win_rate | 0.4828 |
| gross_profit_factor | 0.9366 |
| gross_win_rate | 0.4885 |
| sharpe_ratio | -3.4342 |
| sortino_ratio | -1.2311 |
| max_drawdown | 0.5507 |
| cagr | -0.4380 |
| net_avg_win | 57.4358 |
| net_avg_loss | -83.9334 |
| avg_hold_time_bars | 11.5259 |
| exposure | 0.3342 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
