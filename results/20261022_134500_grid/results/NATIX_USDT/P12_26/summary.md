# EMA Hourly Continuation — NATIX/USDT P12_26

**Symbol:** NATIX/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 713 |
| net_profit_factor | 0.1903 |
| net_win_rate | 0.3114 |
| gross_profit_factor | 0.5442 |
| gross_win_rate | 0.3282 |
| sharpe_ratio | -15.3696 |
| sortino_ratio | -7.9524 |
| max_drawdown | 0.9967 |
| cagr | -0.9845 |
| net_avg_win | 10.5538 |
| net_avg_loss | -25.0705 |
| avg_hold_time_bars | 3.7083 |
| exposure | 0.2203 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
