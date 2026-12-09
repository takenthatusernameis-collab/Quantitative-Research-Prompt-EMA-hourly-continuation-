# EMA Hourly Continuation — ALEPH/USDT P26_55

**Symbol:** ALEPH/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 390 |
| net_profit_factor | 0.3415 |
| net_win_rate | 0.4026 |
| gross_profit_factor | 0.7213 |
| gross_win_rate | 0.4333 |
| sharpe_ratio | -8.0389 |
| sortino_ratio | -3.0319 |
| max_drawdown | 0.8769 |
| cagr | -0.7811 |
| net_avg_win | 28.9131 |
| net_avg_loss | -57.0427 |
| avg_hold_time_bars | 5.5205 |
| exposure | 0.1794 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
