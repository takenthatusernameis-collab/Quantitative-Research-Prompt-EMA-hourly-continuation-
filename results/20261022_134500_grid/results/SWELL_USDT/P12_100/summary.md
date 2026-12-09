# EMA Hourly Continuation — SWELL/USDT P12_100

**Symbol:** SWELL/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 480 |
| net_profit_factor | 0.5125 |
| net_win_rate | 0.4083 |
| gross_profit_factor | 0.7260 |
| gross_win_rate | 0.4125 |
| sharpe_ratio | -6.5669 |
| sortino_ratio | -2.7281 |
| max_drawdown | 0.8512 |
| cagr | -0.7309 |
| net_avg_win | 44.7437 |
| net_avg_loss | -60.2574 |
| avg_hold_time_bars | 12.1979 |
| exposure | 0.4879 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
