# EMA Hourly Continuation — LUMIA/USDT P12_34

**Symbol:** LUMIA/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 582 |
| net_profit_factor | 0.4651 |
| net_win_rate | 0.4467 |
| gross_profit_factor | 0.8117 |
| gross_win_rate | 0.4588 |
| sharpe_ratio | -7.1332 |
| sortino_ratio | -3.2858 |
| max_drawdown | 0.8932 |
| cagr | -0.7928 |
| net_avg_win | 29.6439 |
| net_avg_loss | -51.4596 |
| avg_hold_time_bars | 8.4330 |
| exposure | 0.4057 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
