# EMA Hourly Continuation — SWELL/USDT P50_200

**Symbol:** SWELL/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 296 |
| net_profit_factor | 0.5693 |
| net_win_rate | 0.4459 |
| gross_profit_factor | 0.8339 |
| gross_win_rate | 0.4459 |
| sharpe_ratio | -4.2592 |
| sortino_ratio | -1.3831 |
| max_drawdown | 0.6278 |
| cagr | -0.4899 |
| net_avg_win | 60.3191 |
| net_avg_loss | -85.2749 |
| avg_hold_time_bars | 14.6824 |
| exposure | 0.3622 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
