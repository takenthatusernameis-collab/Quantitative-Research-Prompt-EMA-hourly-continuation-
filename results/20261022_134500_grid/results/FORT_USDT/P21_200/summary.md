# EMA Hourly Continuation — FORT/USDT P21_200

**Symbol:** FORT/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 307 |
| net_profit_factor | 0.5345 |
| net_win_rate | 0.4235 |
| gross_profit_factor | 0.7622 |
| gross_win_rate | 0.4300 |
| sharpe_ratio | -4.5374 |
| sortino_ratio | -1.5165 |
| max_drawdown | 0.6302 |
| cagr | -0.5050 |
| net_avg_win | 54.8633 |
| net_avg_loss | -75.3942 |
| avg_hold_time_bars | 19.2704 |
| exposure | 0.4890 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
