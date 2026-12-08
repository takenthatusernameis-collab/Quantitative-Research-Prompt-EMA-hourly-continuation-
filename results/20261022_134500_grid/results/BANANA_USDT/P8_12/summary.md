# EMA Hourly Continuation — BANANA/USDT P8_12

**Symbol:** BANANA/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 923 |
| net_profit_factor | 0.2644 |
| net_win_rate | 0.3651 |
| gross_profit_factor | 0.7302 |
| gross_win_rate | 0.4334 |
| sharpe_ratio | -16.4445 |
| sortino_ratio | -9.7184 |
| max_drawdown | 0.9991 |
| cagr | -0.9939 |
| net_avg_win | 10.6567 |
| net_avg_loss | -23.1786 |
| avg_hold_time_bars | 2.5829 |
| exposure | 0.1971 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
