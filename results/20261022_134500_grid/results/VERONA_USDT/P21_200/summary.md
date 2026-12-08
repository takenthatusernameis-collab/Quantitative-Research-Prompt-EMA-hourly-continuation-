# EMA Hourly Continuation — VERONA/USDT P21_200

**Symbol:** VERONA/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 248 |
| net_profit_factor | 0.5220 |
| net_win_rate | 0.4073 |
| gross_profit_factor | 0.6911 |
| gross_win_rate | 0.4073 |
| sharpe_ratio | -4.2743 |
| sortino_ratio | -1.2753 |
| max_drawdown | 0.5683 |
| cagr | -0.4524 |
| net_avg_win | 60.7284 |
| net_avg_loss | -79.9332 |
| avg_hold_time_bars | 26.1976 |
| exposure | 0.5414 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
