# EMA Hourly Continuation — BANANA/USDT P50_100

**Symbol:** BANANA/USDT  |  **P_fast:** 50  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 364 |
| net_profit_factor | 0.5829 |
| net_win_rate | 0.4725 |
| gross_profit_factor | 0.9754 |
| gross_win_rate | 0.4890 |
| sharpe_ratio | -4.5512 |
| sortino_ratio | -1.6515 |
| max_drawdown | 0.6688 |
| cagr | -0.5473 |
| net_avg_win | 54.0399 |
| net_avg_loss | -83.0585 |
| avg_hold_time_bars | 7.5495 |
| exposure | 0.2272 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
