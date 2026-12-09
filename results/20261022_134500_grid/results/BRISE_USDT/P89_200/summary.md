# EMA Hourly Continuation — BRISE/USDT P89_200

**Symbol:** BRISE/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 282 |
| net_profit_factor | 0.2498 |
| net_win_rate | 0.2730 |
| gross_profit_factor | 0.3765 |
| gross_win_rate | 0.2730 |
| sharpe_ratio | -9.0585 |
| sortino_ratio | -2.9562 |
| max_drawdown | 0.8546 |
| cagr | -0.7546 |
| net_avg_win | 36.9235 |
| net_avg_loss | -55.5283 |
| avg_hold_time_bars | 8.4823 |
| exposure | 0.1993 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
