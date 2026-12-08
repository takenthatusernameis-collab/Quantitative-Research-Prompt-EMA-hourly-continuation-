# EMA Hourly Continuation — PNUT/USDT P21_55

**Symbol:** PNUT/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 542 |
| net_profit_factor | 0.5361 |
| net_win_rate | 0.4483 |
| gross_profit_factor | 1.0097 |
| gross_win_rate | 0.4686 |
| sharpe_ratio | -7.2592 |
| sortino_ratio | -3.2274 |
| max_drawdown | 0.8857 |
| cagr | -0.7897 |
| net_avg_win | 42.0323 |
| net_avg_loss | -63.7231 |
| avg_hold_time_bars | 5.4244 |
| exposure | 0.2430 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
