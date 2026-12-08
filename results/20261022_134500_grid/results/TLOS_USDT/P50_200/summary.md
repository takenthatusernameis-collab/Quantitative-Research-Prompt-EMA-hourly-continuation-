# EMA Hourly Continuation — TLOS/USDT P50_200

**Symbol:** TLOS/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 155 |
| net_profit_factor | 0.5468 |
| net_win_rate | 0.4774 |
| gross_profit_factor | 0.9462 |
| gross_win_rate | 0.4968 |
| sharpe_ratio | -2.9231 |
| sortino_ratio | -0.6894 |
| max_drawdown | 0.4258 |
| cagr | -0.2911 |
| net_avg_win | 61.2760 |
| net_avg_loss | -102.3794 |
| avg_hold_time_bars | 27.1484 |
| exposure | 0.3507 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
