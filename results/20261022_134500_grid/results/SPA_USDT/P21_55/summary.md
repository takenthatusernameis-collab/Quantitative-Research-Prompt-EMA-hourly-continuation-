# EMA Hourly Continuation — SPA/USDT P21_55

**Symbol:** SPA/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 481 |
| net_profit_factor | 0.3467 |
| net_win_rate | 0.3867 |
| gross_profit_factor | 0.7059 |
| gross_win_rate | 0.4116 |
| sharpe_ratio | -9.0983 |
| sortino_ratio | -3.8545 |
| max_drawdown | 0.9251 |
| cagr | -0.8451 |
| net_avg_win | 26.3164 |
| net_avg_loss | -47.8573 |
| avg_hold_time_bars | 6.5364 |
| exposure | 0.2620 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
