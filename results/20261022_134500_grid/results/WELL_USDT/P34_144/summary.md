# EMA Hourly Continuation — WELL/USDT P34_144

**Symbol:** WELL/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 259 |
| net_profit_factor | 0.6016 |
| net_win_rate | 0.4595 |
| gross_profit_factor | 0.8961 |
| gross_win_rate | 0.4672 |
| sharpe_ratio | -3.6077 |
| sortino_ratio | -1.1089 |
| max_drawdown | 0.5236 |
| cagr | -0.4125 |
| net_avg_win | 65.6701 |
| net_avg_loss | -92.7791 |
| avg_hold_time_bars | 16.6834 |
| exposure | 0.3601 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
