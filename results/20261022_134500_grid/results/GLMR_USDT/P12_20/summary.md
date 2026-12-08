# EMA Hourly Continuation — GLMR/USDT P12_20

**Symbol:** GLMR/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 874 |
| net_profit_factor | 0.3021 |
| net_win_rate | 0.3570 |
| gross_profit_factor | 0.8929 |
| gross_win_rate | 0.3936 |
| sharpe_ratio | -15.5169 |
| sortino_ratio | -8.8966 |
| max_drawdown | 0.9982 |
| cagr | -0.9895 |
| net_avg_win | 13.8462 |
| net_avg_loss | -25.4456 |
| avg_hold_time_bars | 2.6156 |
| exposure | 0.1905 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
