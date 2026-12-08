# EMA Hourly Continuation — ACS/USDT P50_200

**Symbol:** ACS/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 313 |
| net_profit_factor | 0.3337 |
| net_win_rate | 0.3514 |
| gross_profit_factor | 0.5005 |
| gross_win_rate | 0.3546 |
| sharpe_ratio | -7.3347 |
| sortino_ratio | -2.4499 |
| max_drawdown | 0.8112 |
| cagr | -0.6990 |
| net_avg_win | 36.8532 |
| net_avg_loss | -59.8459 |
| avg_hold_time_bars | 16.8339 |
| exposure | 0.4355 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
