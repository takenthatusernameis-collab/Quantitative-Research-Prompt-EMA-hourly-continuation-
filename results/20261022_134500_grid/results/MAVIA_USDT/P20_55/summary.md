# EMA Hourly Continuation — MAVIA/USDT P20_55

**Symbol:** MAVIA/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 585 |
| net_profit_factor | 0.5189 |
| net_win_rate | 0.4444 |
| gross_profit_factor | 0.8944 |
| gross_win_rate | 0.4564 |
| sharpe_ratio | -7.4474 |
| sortino_ratio | -3.4403 |
| max_drawdown | 0.9078 |
| cagr | -0.8121 |
| net_avg_win | 37.2823 |
| net_avg_loss | -57.4792 |
| avg_hold_time_bars | 6.4479 |
| exposure | 0.3143 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
