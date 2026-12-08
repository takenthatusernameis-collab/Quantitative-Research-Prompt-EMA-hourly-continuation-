# EMA Hourly Continuation — DYM/USDT P26_50

**Symbol:** DYM/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 470 |
| net_profit_factor | 0.5108 |
| net_win_rate | 0.4851 |
| gross_profit_factor | 0.9923 |
| gross_win_rate | 0.5043 |
| sharpe_ratio | -5.5877 |
| sortino_ratio | -2.3233 |
| max_drawdown | 0.7868 |
| cagr | -0.6691 |
| net_avg_win | 35.7318 |
| net_avg_loss | -65.9021 |
| avg_hold_time_bars | 5.1340 |
| exposure | 0.2011 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
