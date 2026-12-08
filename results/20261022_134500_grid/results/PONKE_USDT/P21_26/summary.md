# EMA Hourly Continuation — PONKE/USDT P21_26

**Symbol:** PONKE/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 744 |
| net_profit_factor | 0.2775 |
| net_win_rate | 0.2890 |
| gross_profit_factor | 0.6666 |
| gross_win_rate | 0.3185 |
| sharpe_ratio | -17.1521 |
| sortino_ratio | -9.1662 |
| max_drawdown | 0.9987 |
| cagr | -0.9917 |
| net_avg_win | 17.8381 |
| net_avg_loss | -26.1283 |
| avg_hold_time_bars | 2.3360 |
| exposure | 0.1437 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
