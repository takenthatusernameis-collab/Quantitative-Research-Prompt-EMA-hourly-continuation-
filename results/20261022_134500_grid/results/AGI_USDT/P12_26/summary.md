# EMA Hourly Continuation — AGI/USDT P12_26

**Symbol:** AGI/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 586 |
| net_profit_factor | 0.4345 |
| net_win_rate | 0.4608 |
| gross_profit_factor | 0.9867 |
| gross_win_rate | 0.4829 |
| sharpe_ratio | -7.8041 |
| sortino_ratio | -3.5967 |
| max_drawdown | 0.9124 |
| cagr | -0.8301 |
| net_avg_win | 25.9461 |
| net_avg_loss | -51.0224 |
| avg_hold_time_bars | 5.4761 |
| exposure | 0.2674 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
