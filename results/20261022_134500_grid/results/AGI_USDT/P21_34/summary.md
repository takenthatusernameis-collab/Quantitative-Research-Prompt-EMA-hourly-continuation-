# EMA Hourly Continuation — AGI/USDT P21_34

**Symbol:** AGI/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 510 |
| net_profit_factor | 0.3732 |
| net_win_rate | 0.4294 |
| gross_profit_factor | 0.9163 |
| gross_win_rate | 0.4588 |
| sharpe_ratio | -8.3727 |
| sortino_ratio | -3.6179 |
| max_drawdown | 0.9156 |
| cagr | -0.8340 |
| net_avg_win | 24.8624 |
| net_avg_loss | -50.1394 |
| avg_hold_time_bars | 4.7569 |
| exposure | 0.2022 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
