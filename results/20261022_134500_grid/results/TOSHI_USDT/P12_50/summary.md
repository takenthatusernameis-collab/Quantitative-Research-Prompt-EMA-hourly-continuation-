# EMA Hourly Continuation — TOSHI/USDT P12_50

**Symbol:** TOSHI/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 583 |
| net_profit_factor | 0.5208 |
| net_win_rate | 0.4494 |
| gross_profit_factor | 0.8443 |
| gross_win_rate | 0.4597 |
| sharpe_ratio | -6.8671 |
| sortino_ratio | -3.1340 |
| max_drawdown | 0.8790 |
| cagr | -0.7818 |
| net_avg_win | 36.4085 |
| net_avg_loss | -57.0644 |
| avg_hold_time_bars | 7.8868 |
| exposure | 0.3800 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
