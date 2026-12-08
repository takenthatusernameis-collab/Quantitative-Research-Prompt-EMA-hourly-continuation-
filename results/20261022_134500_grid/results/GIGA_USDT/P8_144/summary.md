# EMA Hourly Continuation — GIGA/USDT P8_144

**Symbol:** GIGA/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 343 |
| net_profit_factor | 0.5875 |
| net_win_rate | 0.4286 |
| gross_profit_factor | 0.7976 |
| gross_win_rate | 0.4344 |
| sharpe_ratio | -4.4387 |
| sortino_ratio | -1.5648 |
| max_drawdown | 0.6525 |
| cagr | -0.5186 |
| net_avg_win | 61.5789 |
| net_avg_loss | -78.6158 |
| avg_hold_time_bars | 23.9242 |
| exposure | 0.6782 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
