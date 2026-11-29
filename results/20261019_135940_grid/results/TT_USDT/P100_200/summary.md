# EMA Hourly Continuation — TT/USDT P100_200

**Symbol:** TT/USDT  |  **P_fast:** 100  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 630 |
| net_profit_factor | 0.3090 |
| net_win_rate | 0.2857 |
| gross_profit_factor | 0.5483 |
| gross_win_rate | 0.2937 |
| sharpe_ratio | -10.1558 |
| sortino_ratio | -3.6191 |
| max_drawdown | 0.9894 |
| cagr | -0.8329 |
| net_avg_win | 24.5760 |
| net_avg_loss | -31.8090 |
| avg_hold_time_bars | 9.0365 |
| exposure | 0.2576 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
