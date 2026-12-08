# EMA Hourly Continuation — DRIFT/USDT P12_144

**Symbol:** DRIFT/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 204 |
| net_profit_factor | 0.8649 |
| net_win_rate | 0.5343 |
| gross_profit_factor | 1.1654 |
| gross_win_rate | 0.5392 |
| sharpe_ratio | -0.8617 |
| sortino_ratio | -0.2390 |
| max_drawdown | 0.2284 |
| cagr | -0.1080 |
| net_avg_win | 85.0409 |
| net_avg_loss | -112.8206 |
| avg_hold_time_bars | 41.1176 |
| exposure | 0.6990 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
