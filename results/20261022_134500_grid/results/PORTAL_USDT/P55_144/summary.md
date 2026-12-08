# EMA Hourly Continuation — PORTAL/USDT P55_144

**Symbol:** PORTAL/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 334 |
| net_profit_factor | 0.5575 |
| net_win_rate | 0.4521 |
| gross_profit_factor | 0.8547 |
| gross_win_rate | 0.4551 |
| sharpe_ratio | -4.5499 |
| sortino_ratio | -1.5850 |
| max_drawdown | 0.6595 |
| cagr | -0.5335 |
| net_avg_win | 54.0689 |
| net_avg_loss | -80.0292 |
| avg_hold_time_bars | 9.9880 |
| exposure | 0.2780 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
