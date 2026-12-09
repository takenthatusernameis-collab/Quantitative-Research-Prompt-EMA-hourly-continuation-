# EMA Hourly Continuation — NAVX/USDT P12_89

**Symbol:** NAVX/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 408 |
| net_profit_factor | 0.5684 |
| net_win_rate | 0.4485 |
| gross_profit_factor | 0.8310 |
| gross_win_rate | 0.4485 |
| sharpe_ratio | -4.8571 |
| sortino_ratio | -1.8663 |
| max_drawdown | 0.7070 |
| cagr | -0.5891 |
| net_avg_win | 50.6771 |
| net_avg_loss | -72.5180 |
| avg_hold_time_bars | 16.7328 |
| exposure | 0.5689 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
