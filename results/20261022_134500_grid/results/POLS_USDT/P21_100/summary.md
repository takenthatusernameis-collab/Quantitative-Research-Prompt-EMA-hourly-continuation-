# EMA Hourly Continuation — POLS/USDT P21_100

**Symbol:** POLS/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 506 |
| net_profit_factor | 0.3800 |
| net_win_rate | 0.3577 |
| gross_profit_factor | 0.6169 |
| gross_win_rate | 0.3696 |
| sharpe_ratio | -9.1997 |
| sortino_ratio | -3.9510 |
| max_drawdown | 0.9302 |
| cagr | -0.8477 |
| net_avg_win | 31.2882 |
| net_avg_loss | -45.8584 |
| avg_hold_time_bars | 10.3814 |
| exposure | 0.4377 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
