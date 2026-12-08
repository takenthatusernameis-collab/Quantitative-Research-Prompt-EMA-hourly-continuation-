# EMA Hourly Continuation — LUMIA/USDT P21_34

**Symbol:** LUMIA/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 549 |
| net_profit_factor | 0.3272 |
| net_win_rate | 0.4189 |
| gross_profit_factor | 0.6723 |
| gross_win_rate | 0.4408 |
| sharpe_ratio | -9.0738 |
| sortino_ratio | -4.0693 |
| max_drawdown | 0.9403 |
| cagr | -0.8662 |
| net_avg_win | 19.8318 |
| net_avg_loss | -43.6970 |
| avg_hold_time_bars | 6.9490 |
| exposure | 0.3153 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
