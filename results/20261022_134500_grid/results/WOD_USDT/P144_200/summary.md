# EMA Hourly Continuation — WOD/USDT P144_200

**Symbol:** WOD/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 177 |
| net_profit_factor | 0.5443 |
| net_win_rate | 0.4520 |
| gross_profit_factor | 0.9068 |
| gross_win_rate | 0.4746 |
| sharpe_ratio | -3.1739 |
| sortino_ratio | -0.7948 |
| max_drawdown | 0.4162 |
| cagr | -0.3207 |
| net_avg_win | 61.3997 |
| net_avg_loss | -93.0310 |
| avg_hold_time_bars | 8.6554 |
| exposure | 0.1277 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
