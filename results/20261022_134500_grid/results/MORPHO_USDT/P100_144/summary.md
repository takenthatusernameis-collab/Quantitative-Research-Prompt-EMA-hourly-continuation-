# EMA Hourly Continuation — MORPHO/USDT P100_144

**Symbol:** MORPHO/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 306 |
| net_profit_factor | 0.4562 |
| net_win_rate | 0.4641 |
| gross_profit_factor | 0.8547 |
| gross_win_rate | 0.4706 |
| sharpe_ratio | -5.5233 |
| sortino_ratio | -1.8658 |
| max_drawdown | 0.7133 |
| cagr | -0.5926 |
| net_avg_win | 41.8100 |
| net_avg_loss | -79.3559 |
| avg_hold_time_bars | 3.9510 |
| exposure | 0.1008 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
