# EMA Hourly Continuation — TOKEN/USDT P12_144

**Symbol:** TOKEN/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 309 |
| net_profit_factor | 0.5754 |
| net_win_rate | 0.4595 |
| gross_profit_factor | 0.9332 |
| gross_win_rate | 0.4854 |
| sharpe_ratio | -4.0713 |
| sortino_ratio | -1.3461 |
| max_drawdown | 0.6148 |
| cagr | -0.4884 |
| net_avg_win | 57.3270 |
| net_avg_loss | -84.7137 |
| avg_hold_time_bars | 24.2945 |
| exposure | 0.6256 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
