# EMA Hourly Continuation — POLS/USDT P8_26

**Symbol:** POLS/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 886 |
| net_profit_factor | 0.3377 |
| net_win_rate | 0.3454 |
| gross_profit_factor | 0.6579 |
| gross_win_rate | 0.3646 |
| sharpe_ratio | -14.2684 |
| sortino_ratio | -8.1788 |
| max_drawdown | 0.9959 |
| cagr | -0.9817 |
| net_avg_win | 16.5935 |
| net_avg_loss | -25.9240 |
| avg_hold_time_bars | 4.9199 |
| exposure | 0.3633 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
