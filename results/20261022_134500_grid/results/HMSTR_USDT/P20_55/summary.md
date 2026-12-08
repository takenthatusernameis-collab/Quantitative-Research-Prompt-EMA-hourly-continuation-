# EMA Hourly Continuation — HMSTR/USDT P20_55

**Symbol:** HMSTR/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 567 |
| net_profit_factor | 0.4310 |
| net_win_rate | 0.4356 |
| gross_profit_factor | 0.7975 |
| gross_win_rate | 0.4515 |
| sharpe_ratio | -8.1737 |
| sortino_ratio | -3.7075 |
| max_drawdown | 0.9276 |
| cagr | -0.8416 |
| net_avg_win | 28.2061 |
| net_avg_loss | -50.5175 |
| avg_hold_time_bars | 5.4198 |
| exposure | 0.2561 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
