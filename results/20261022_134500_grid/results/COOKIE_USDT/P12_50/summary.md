# EMA Hourly Continuation — COOKIE/USDT P12_50

**Symbol:** COOKIE/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 571 |
| net_profit_factor | 0.4929 |
| net_win_rate | 0.4308 |
| gross_profit_factor | 0.7856 |
| gross_win_rate | 0.4378 |
| sharpe_ratio | -7.4597 |
| sortino_ratio | -3.3835 |
| max_drawdown | 0.9026 |
| cagr | -0.8097 |
| net_avg_win | 35.4385 |
| net_avg_loss | -54.4221 |
| avg_hold_time_bars | 8.1576 |
| exposure | 0.3882 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
