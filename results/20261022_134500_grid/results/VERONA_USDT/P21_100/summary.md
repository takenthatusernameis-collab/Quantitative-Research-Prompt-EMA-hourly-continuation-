# EMA Hourly Continuation — VERONA/USDT P21_100

**Symbol:** VERONA/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 315 |
| net_profit_factor | 0.3983 |
| net_win_rate | 0.3746 |
| gross_profit_factor | 0.5920 |
| gross_win_rate | 0.3778 |
| sharpe_ratio | -6.4682 |
| sortino_ratio | -2.1854 |
| max_drawdown | 0.7664 |
| cagr | -0.6492 |
| net_avg_win | 42.7362 |
| net_avg_loss | -64.2712 |
| avg_hold_time_bars | 14.0794 |
| exposure | 0.3696 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
