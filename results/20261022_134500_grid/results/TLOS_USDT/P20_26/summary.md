# EMA Hourly Continuation — TLOS/USDT P20_26

**Symbol:** TLOS/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 481 |
| net_profit_factor | 0.1519 |
| net_win_rate | 0.2682 |
| gross_profit_factor | 0.7032 |
| gross_win_rate | 0.3638 |
| sharpe_ratio | -16.4046 |
| sortino_ratio | -7.6912 |
| max_drawdown | 0.9977 |
| cagr | -0.9880 |
| net_avg_win | 13.8526 |
| net_avg_loss | -33.4190 |
| avg_hold_time_bars | 2.7318 |
| exposure | 0.1095 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
