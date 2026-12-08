# EMA Hourly Continuation — PNUT/USDT P8_144

**Symbol:** PNUT/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 266 |
| net_profit_factor | 0.5176 |
| net_win_rate | 0.4286 |
| gross_profit_factor | 0.7643 |
| gross_win_rate | 0.4361 |
| sharpe_ratio | -4.4313 |
| sortino_ratio | -1.3688 |
| max_drawdown | 0.6036 |
| cagr | -0.4811 |
| net_avg_win | 56.0898 |
| net_avg_loss | -81.2683 |
| avg_hold_time_bars | 34.2406 |
| exposure | 0.7528 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
