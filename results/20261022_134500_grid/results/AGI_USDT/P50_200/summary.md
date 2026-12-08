# EMA Hourly Continuation — AGI/USDT P50_200

**Symbol:** AGI/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 166 |
| net_profit_factor | 0.7153 |
| net_win_rate | 0.4940 |
| gross_profit_factor | 1.0032 |
| gross_win_rate | 0.5000 |
| sharpe_ratio | -1.7271 |
| sortino_ratio | -0.4262 |
| max_drawdown | 0.2546 |
| cagr | -0.1810 |
| net_avg_win | 73.3131 |
| net_avg_loss | -100.0573 |
| avg_hold_time_bars | 33.3253 |
| exposure | 0.4610 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
