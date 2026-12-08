# EMA Hourly Continuation — GHX/USDT P26_100

**Symbol:** GHX/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 424 |
| net_profit_factor | 0.3096 |
| net_win_rate | 0.3656 |
| gross_profit_factor | 0.5602 |
| gross_win_rate | 0.3821 |
| sharpe_ratio | -8.6036 |
| sortino_ratio | -3.3774 |
| max_drawdown | 0.8999 |
| cagr | -0.8105 |
| net_avg_win | 25.9616 |
| net_avg_loss | -48.3258 |
| avg_hold_time_bars | 9.1627 |
| exposure | 0.3237 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
