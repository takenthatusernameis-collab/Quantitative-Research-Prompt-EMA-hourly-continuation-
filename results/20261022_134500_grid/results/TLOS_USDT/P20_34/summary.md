# EMA Hourly Continuation — TLOS/USDT P20_34

**Symbol:** TLOS/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 449 |
| net_profit_factor | 0.2553 |
| net_win_rate | 0.3385 |
| gross_profit_factor | 0.8233 |
| gross_win_rate | 0.4009 |
| sharpe_ratio | -12.9188 |
| sortino_ratio | -5.4668 |
| max_drawdown | 0.9839 |
| cagr | -0.9509 |
| net_avg_win | 22.1871 |
| net_avg_loss | -44.4829 |
| avg_hold_time_bars | 4.0379 |
| exposure | 0.1511 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
