# EMA Hourly Continuation — DMTR/USDT P21_100

**Symbol:** DMTR/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 331 |
| net_profit_factor | 0.6192 |
| net_win_rate | 0.4592 |
| gross_profit_factor | 0.9448 |
| gross_win_rate | 0.4773 |
| sharpe_ratio | -3.9781 |
| sortino_ratio | -1.3860 |
| max_drawdown | 0.6145 |
| cagr | -0.4799 |
| net_avg_win | 63.2891 |
| net_avg_loss | -86.7890 |
| avg_hold_time_bars | 12.5015 |
| exposure | 0.3448 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
