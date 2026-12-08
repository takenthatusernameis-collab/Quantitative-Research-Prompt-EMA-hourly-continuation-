# EMA Hourly Continuation — NAKA/USDT P12_144

**Symbol:** NAKA/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 253 |
| net_profit_factor | 0.6067 |
| net_win_rate | 0.4625 |
| gross_profit_factor | 0.8851 |
| gross_win_rate | 0.4664 |
| sharpe_ratio | -3.5391 |
| sortino_ratio | -1.0503 |
| max_drawdown | 0.5284 |
| cagr | -0.4115 |
| net_avg_win | 68.0527 |
| net_avg_loss | -96.5031 |
| avg_hold_time_bars | 31.9328 |
| exposure | 0.6733 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
