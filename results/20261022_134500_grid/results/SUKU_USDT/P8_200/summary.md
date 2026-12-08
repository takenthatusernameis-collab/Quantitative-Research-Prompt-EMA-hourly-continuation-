# EMA Hourly Continuation — SUKU/USDT P8_200

**Symbol:** SUKU/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 573 |
| net_profit_factor | 0.6918 |
| net_win_rate | 0.4660 |
| gross_profit_factor | 0.9793 |
| gross_win_rate | 0.4695 |
| sharpe_ratio | -3.4941 |
| sortino_ratio | -1.1694 |
| max_drawdown | 0.7667 |
| cagr | -0.4282 |
| net_avg_win | 63.4106 |
| net_avg_loss | -79.9795 |
| avg_hold_time_bars | 25.7696 |
| exposure | 0.6712 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
