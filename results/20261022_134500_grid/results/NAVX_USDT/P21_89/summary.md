# EMA Hourly Continuation — NAVX/USDT P21_89

**Symbol:** NAVX/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 415 |
| net_profit_factor | 0.4470 |
| net_win_rate | 0.4048 |
| gross_profit_factor | 0.6759 |
| gross_win_rate | 0.4120 |
| sharpe_ratio | -6.4487 |
| sortino_ratio | -2.5081 |
| max_drawdown | 0.8118 |
| cagr | -0.6926 |
| net_avg_win | 38.5525 |
| net_avg_loss | -58.6607 |
| avg_hold_time_bars | 10.6361 |
| exposure | 0.3678 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
