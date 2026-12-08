# EMA Hourly Continuation — QTUM/USDT P12_34

**Symbol:** QTUM/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 484 |
| net_profit_factor | 0.4432 |
| net_win_rate | 0.4112 |
| gross_profit_factor | 0.8351 |
| gross_win_rate | 0.4380 |
| sharpe_ratio | -8.2497 |
| sortino_ratio | -3.4714 |
| max_drawdown | 0.9081 |
| cagr | -0.8185 |
| net_avg_win | 36.1327 |
| net_avg_loss | -56.9284 |
| avg_hold_time_bars | 8.2851 |
| exposure | 0.3342 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
