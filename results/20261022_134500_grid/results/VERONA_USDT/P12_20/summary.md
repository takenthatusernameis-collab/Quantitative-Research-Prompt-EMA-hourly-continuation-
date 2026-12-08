# EMA Hourly Continuation — VERONA/USDT P12_20

**Symbol:** VERONA/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 597 |
| net_profit_factor | 0.2843 |
| net_win_rate | 0.3534 |
| gross_profit_factor | 0.6683 |
| gross_win_rate | 0.3970 |
| sharpe_ratio | -13.2995 |
| sortino_ratio | -6.2867 |
| max_drawdown | 0.9902 |
| cagr | -0.9650 |
| net_avg_win | 18.6372 |
| net_avg_loss | -35.8317 |
| avg_hold_time_bars | 3.2261 |
| exposure | 0.1605 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
