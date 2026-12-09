# EMA Hourly Continuation — SCR/USDT P8_144

**Symbol:** SCR/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 270 |
| net_profit_factor | 0.6830 |
| net_win_rate | 0.5111 |
| gross_profit_factor | 1.0330 |
| gross_win_rate | 0.5148 |
| sharpe_ratio | -2.4377 |
| sortino_ratio | -0.7526 |
| max_drawdown | 0.4423 |
| cagr | -0.3131 |
| net_avg_win | 62.7888 |
| net_avg_loss | -96.1120 |
| avg_hold_time_bars | 32.5148 |
| exposure | 0.7316 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
