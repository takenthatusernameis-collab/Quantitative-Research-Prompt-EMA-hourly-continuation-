# EMA Hourly Continuation — ZEUS/USDT P21_26

**Symbol:** ZEUS/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 843 |
| net_profit_factor | 0.3019 |
| net_win_rate | 0.3215 |
| gross_profit_factor | 0.7475 |
| gross_win_rate | 0.3476 |
| sharpe_ratio | -16.7180 |
| sortino_ratio | -9.4244 |
| max_drawdown | 0.9988 |
| cagr | -0.9926 |
| net_avg_win | 15.9381 |
| net_avg_loss | -25.0126 |
| avg_hold_time_bars | 1.8102 |
| exposure | 0.1272 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
