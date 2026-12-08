# EMA Hourly Continuation — LUMIA/USDT P26_34

**Symbol:** LUMIA/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 544 |
| net_profit_factor | 0.2739 |
| net_win_rate | 0.3934 |
| gross_profit_factor | 0.6529 |
| gross_win_rate | 0.4338 |
| sharpe_ratio | -10.5248 |
| sortino_ratio | -4.7229 |
| max_drawdown | 0.9626 |
| cagr | -0.9069 |
| net_avg_win | 16.9609 |
| net_avg_loss | -40.1605 |
| avg_hold_time_bars | 6.3088 |
| exposure | 0.2837 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
