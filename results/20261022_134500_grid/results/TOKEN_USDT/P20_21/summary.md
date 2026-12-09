# EMA Hourly Continuation — TOKEN/USDT P20_21

**Symbol:** TOKEN/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 655 |
| net_profit_factor | 0.1413 |
| net_win_rate | 0.3023 |
| gross_profit_factor | 0.6183 |
| gross_win_rate | 0.3924 |
| sharpe_ratio | -17.4289 |
| sortino_ratio | -9.1375 |
| max_drawdown | 0.9991 |
| cagr | -0.9939 |
| net_avg_win | 8.3045 |
| net_avg_loss | -25.4596 |
| avg_hold_time_bars | 2.0153 |
| exposure | 0.1100 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
