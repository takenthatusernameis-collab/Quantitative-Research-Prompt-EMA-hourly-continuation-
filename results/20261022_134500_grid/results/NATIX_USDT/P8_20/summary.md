# EMA Hourly Continuation — NATIX/USDT P8_20

**Symbol:** NATIX/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 853 |
| net_profit_factor | 0.1966 |
| net_win_rate | 0.3283 |
| gross_profit_factor | 0.6089 |
| gross_win_rate | 0.3587 |
| sharpe_ratio | -15.9736 |
| sortino_ratio | -8.9544 |
| max_drawdown | 0.9986 |
| cagr | -0.9915 |
| net_avg_win | 8.7293 |
| net_avg_loss | -21.6922 |
| avg_hold_time_bars | 3.7866 |
| exposure | 0.2692 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
