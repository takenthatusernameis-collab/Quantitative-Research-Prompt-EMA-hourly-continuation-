# EMA Hourly Continuation — GLMR/USDT P8_20

**Symbol:** GLMR/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 960 |
| net_profit_factor | 0.3047 |
| net_win_rate | 0.3667 |
| gross_profit_factor | 0.7875 |
| gross_win_rate | 0.3927 |
| sharpe_ratio | -14.9879 |
| sortino_ratio | -8.9122 |
| max_drawdown | 0.9981 |
| cagr | -0.9890 |
| net_avg_win | 12.4212 |
| net_avg_loss | -23.6043 |
| avg_hold_time_bars | 3.1521 |
| exposure | 0.2522 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
