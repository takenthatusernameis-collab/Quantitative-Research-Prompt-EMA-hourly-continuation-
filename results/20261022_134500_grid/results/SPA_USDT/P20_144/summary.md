# EMA Hourly Continuation — SPA/USDT P20_144

**Symbol:** SPA/USDT  |  **P_fast:** 20  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 317 |
| net_profit_factor | 0.4355 |
| net_win_rate | 0.4196 |
| gross_profit_factor | 0.7384 |
| gross_win_rate | 0.4290 |
| sharpe_ratio | -5.8184 |
| sortino_ratio | -1.9699 |
| max_drawdown | 0.7384 |
| cagr | -0.6176 |
| net_avg_win | 42.4509 |
| net_avg_loss | -70.4644 |
| avg_hold_time_bars | 19.3849 |
| exposure | 0.5121 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
