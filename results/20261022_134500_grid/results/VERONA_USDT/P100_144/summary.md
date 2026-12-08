# EMA Hourly Continuation — VERONA/USDT P100_144

**Symbol:** VERONA/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 222 |
| net_profit_factor | 0.4373 |
| net_win_rate | 0.4324 |
| gross_profit_factor | 0.8169 |
| gross_win_rate | 0.4505 |
| sharpe_ratio | -4.6374 |
| sortino_ratio | -1.3279 |
| max_drawdown | 0.5702 |
| cagr | -0.4602 |
| net_avg_win | 46.1585 |
| net_avg_loss | -80.4244 |
| avg_hold_time_bars | 5.9505 |
| exposure | 0.1101 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
