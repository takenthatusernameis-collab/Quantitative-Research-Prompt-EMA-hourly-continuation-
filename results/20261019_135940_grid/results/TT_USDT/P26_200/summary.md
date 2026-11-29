# EMA Hourly Continuation — TT/USDT P26_200

**Symbol:** TT/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 596 |
| net_profit_factor | 0.4051 |
| net_win_rate | 0.3356 |
| gross_profit_factor | 0.5981 |
| gross_win_rate | 0.3372 |
| sharpe_ratio | -7.5870 |
| sortino_ratio | -2.5898 |
| max_drawdown | 0.9582 |
| cagr | -0.7132 |
| net_avg_win | 32.5961 |
| net_avg_loss | -40.6335 |
| avg_hold_time_bars | 21.3104 |
| exposure | 0.5747 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
