# EMA Hourly Continuation — HMSTR/USDT P50_144

**Symbol:** HMSTR/USDT  |  **P_fast:** 50  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 304 |
| net_profit_factor | 0.5439 |
| net_win_rate | 0.4572 |
| gross_profit_factor | 0.8318 |
| gross_win_rate | 0.4605 |
| sharpe_ratio | -4.3417 |
| sortino_ratio | -1.4431 |
| max_drawdown | 0.6333 |
| cagr | -0.5006 |
| net_avg_win | 52.6409 |
| net_avg_loss | -81.5377 |
| avg_hold_time_bars | 11.0395 |
| exposure | 0.2797 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
