# EMA Hourly Continuation — DAO/USDT P20_89

**Symbol:** DAO/USDT  |  **P_fast:** 20  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 592 |
| net_profit_factor | 0.2318 |
| net_win_rate | 0.2956 |
| gross_profit_factor | 0.4314 |
| gross_win_rate | 0.3108 |
| sharpe_ratio | -13.0714 |
| sortino_ratio | -6.1361 |
| max_drawdown | 0.9853 |
| cagr | -0.9526 |
| net_avg_win | 16.9825 |
| net_avg_loss | -30.7397 |
| avg_hold_time_bars | 8.1976 |
| exposure | 0.4044 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
