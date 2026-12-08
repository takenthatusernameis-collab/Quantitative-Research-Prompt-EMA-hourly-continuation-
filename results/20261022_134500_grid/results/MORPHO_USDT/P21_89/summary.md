# EMA Hourly Continuation — MORPHO/USDT P21_89

**Symbol:** MORPHO/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 403 |
| net_profit_factor | 0.4995 |
| net_win_rate | 0.4417 |
| gross_profit_factor | 0.7906 |
| gross_win_rate | 0.4516 |
| sharpe_ratio | -5.5449 |
| sortino_ratio | -2.1381 |
| max_drawdown | 0.7612 |
| cagr | -0.6351 |
| net_avg_win | 41.9656 |
| net_avg_loss | -66.4714 |
| avg_hold_time_bars | 10.1042 |
| exposure | 0.3393 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
