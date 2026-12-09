# EMA Hourly Continuation — DENT/USDT P21_26

**Symbol:** DENT/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 806 |
| net_profit_factor | 0.2021 |
| net_win_rate | 0.2605 |
| gross_profit_factor | 0.5962 |
| gross_win_rate | 0.2978 |
| sharpe_ratio | -18.2027 |
| sortino_ratio | -10.1312 |
| max_drawdown | 0.9992 |
| cagr | -0.9947 |
| net_avg_win | 12.0512 |
| net_avg_loss | -21.0119 |
| avg_hold_time_bars | 2.3511 |
| exposure | 0.1579 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
