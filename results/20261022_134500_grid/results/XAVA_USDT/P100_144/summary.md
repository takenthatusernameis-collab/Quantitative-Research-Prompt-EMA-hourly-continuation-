# EMA Hourly Continuation — XAVA/USDT P100_144

**Symbol:** XAVA/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 201 |
| net_profit_factor | 0.3261 |
| net_win_rate | 0.4229 |
| gross_profit_factor | 0.8814 |
| gross_win_rate | 0.4677 |
| sharpe_ratio | -5.8848 |
| sortino_ratio | -1.6295 |
| max_drawdown | 0.6741 |
| cagr | -0.5499 |
| net_avg_win | 37.8584 |
| net_avg_loss | -85.0617 |
| avg_hold_time_bars | 6.4478 |
| exposure | 0.1080 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
