# EMA Hourly Continuation — DAO/USDT P8_200

**Symbol:** DAO/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 407 |
| net_profit_factor | 0.3098 |
| net_win_rate | 0.3440 |
| gross_profit_factor | 0.4786 |
| gross_win_rate | 0.3538 |
| sharpe_ratio | -8.4017 |
| sortino_ratio | -3.2342 |
| max_drawdown | 0.8845 |
| cagr | -0.7902 |
| net_avg_win | 28.2817 |
| net_avg_loss | -47.8707 |
| avg_hold_time_bars | 21.1646 |
| exposure | 0.7178 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
