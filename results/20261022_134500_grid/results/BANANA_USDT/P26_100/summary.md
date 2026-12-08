# EMA Hourly Continuation — BANANA/USDT P26_100

**Symbol:** BANANA/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 360 |
| net_profit_factor | 0.6447 |
| net_win_rate | 0.4806 |
| gross_profit_factor | 0.9965 |
| gross_win_rate | 0.4917 |
| sharpe_ratio | -3.8896 |
| sortino_ratio | -1.4072 |
| max_drawdown | 0.6397 |
| cagr | -0.4857 |
| net_avg_win | 63.0071 |
| net_avg_loss | -90.4172 |
| avg_hold_time_bars | 13.5861 |
| exposure | 0.4043 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
