# EMA Hourly Continuation — DRIFT/USDT P8_12

**Symbol:** DRIFT/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 954 |
| net_profit_factor | 0.3043 |
| net_win_rate | 0.3952 |
| gross_profit_factor | 0.8296 |
| gross_win_rate | 0.4266 |
| sharpe_ratio | -14.9486 |
| sortino_ratio | -8.8970 |
| max_drawdown | 0.9982 |
| cagr | -0.9901 |
| net_avg_win | 11.5826 |
| net_avg_loss | -24.8676 |
| avg_hold_time_bars | 2.1101 |
| exposure | 0.1678 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
