# EMA Hourly Continuation — SWELL/USDT P100_200

**Symbol:** SWELL/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 305 |
| net_profit_factor | 0.5225 |
| net_win_rate | 0.4459 |
| gross_profit_factor | 0.8341 |
| gross_win_rate | 0.4557 |
| sharpe_ratio | -4.8674 |
| sortino_ratio | -1.6256 |
| max_drawdown | 0.6821 |
| cagr | -0.5442 |
| net_avg_win | 53.0280 |
| net_avg_loss | -81.6749 |
| avg_hold_time_bars | 7.1213 |
| exposure | 0.1810 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
