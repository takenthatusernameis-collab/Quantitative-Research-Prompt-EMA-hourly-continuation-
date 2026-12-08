# EMA Hourly Continuation — DMTR/USDT P89_100

**Symbol:** DMTR/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 253 |
| net_profit_factor | 0.2261 |
| net_win_rate | 0.3399 |
| gross_profit_factor | 0.7110 |
| gross_win_rate | 0.4111 |
| sharpe_ratio | -8.9872 |
| sortino_ratio | -2.8501 |
| max_drawdown | 0.8735 |
| cagr | -0.7760 |
| net_avg_win | 29.5897 |
| net_avg_loss | -67.4059 |
| avg_hold_time_bars | 3.4190 |
| exposure | 0.0721 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
