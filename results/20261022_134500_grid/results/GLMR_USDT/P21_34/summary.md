# EMA Hourly Continuation — GLMR/USDT P21_34

**Symbol:** GLMR/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 697 |
| net_profit_factor | 0.3587 |
| net_win_rate | 0.4003 |
| gross_profit_factor | 0.8578 |
| gross_win_rate | 0.4218 |
| sharpe_ratio | -11.7387 |
| sortino_ratio | -5.9575 |
| max_drawdown | 0.9846 |
| cagr | -0.9500 |
| net_avg_win | 19.7138 |
| net_avg_loss | -36.6869 |
| avg_hold_time_bars | 2.8221 |
| exposure | 0.1639 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
