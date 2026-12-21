# EMA Hourly Continuation — HEART/USDT P12_50

**Symbol:** HEART/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 833 |
| net_profit_factor | 0.5107 |
| net_win_rate | 0.4346 |
| gross_profit_factor | 0.7843 |
| gross_win_rate | 0.4406 |
| sharpe_ratio | -6.3260 |
| sortino_ratio | -2.5566 |
| max_drawdown | 0.9601 |
| cagr | -0.7174 |
| net_avg_win | 27.6248 |
| net_avg_loss | -41.5745 |
| avg_hold_time_bars | 9.3842 |
| exposure | 0.3553 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
