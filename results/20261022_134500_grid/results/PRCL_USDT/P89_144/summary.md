# EMA Hourly Continuation — PRCL/USDT P89_144

**Symbol:** PRCL/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 374 |
| net_profit_factor | 0.4300 |
| net_win_rate | 0.3663 |
| gross_profit_factor | 0.6821 |
| gross_win_rate | 0.3850 |
| sharpe_ratio | -7.9701 |
| sortino_ratio | -2.9341 |
| max_drawdown | 0.8717 |
| cagr | -0.7646 |
| net_avg_win | 47.5986 |
| net_avg_loss | -63.9865 |
| avg_hold_time_bars | 4.7888 |
| exposure | 0.1480 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
