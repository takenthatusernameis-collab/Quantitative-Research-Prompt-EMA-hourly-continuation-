# EMA Hourly Continuation — F/USDT P26_100

**Symbol:** F/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 364 |
| net_profit_factor | 0.5885 |
| net_win_rate | 0.4615 |
| gross_profit_factor | 0.9493 |
| gross_win_rate | 0.4698 |
| sharpe_ratio | -4.8642 |
| sortino_ratio | -1.7668 |
| max_drawdown | 0.6993 |
| cagr | -0.5723 |
| net_avg_win | 58.5364 |
| net_avg_loss | -85.2538 |
| avg_hold_time_bars | 13.0714 |
| exposure | 0.3965 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
