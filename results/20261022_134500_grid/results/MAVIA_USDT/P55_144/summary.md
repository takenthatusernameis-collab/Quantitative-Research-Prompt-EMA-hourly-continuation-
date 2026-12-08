# EMA Hourly Continuation — MAVIA/USDT P55_144

**Symbol:** MAVIA/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 296 |
| net_profit_factor | 0.5101 |
| net_win_rate | 0.4392 |
| gross_profit_factor | 0.8206 |
| gross_win_rate | 0.4527 |
| sharpe_ratio | -4.7328 |
| sortino_ratio | -1.5587 |
| max_drawdown | 0.6371 |
| cagr | -0.5229 |
| net_avg_win | 51.0286 |
| net_avg_loss | -78.3405 |
| avg_hold_time_bars | 10.6588 |
| exposure | 0.2629 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
