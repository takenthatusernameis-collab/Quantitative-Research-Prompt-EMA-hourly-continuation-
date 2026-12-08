# EMA Hourly Continuation — NATIX/USDT P8_200

**Symbol:** NATIX/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 119 |
| net_profit_factor | 0.7230 |
| net_win_rate | 0.4706 |
| gross_profit_factor | 0.9026 |
| gross_win_rate | 0.4790 |
| sharpe_ratio | -1.4305 |
| sortino_ratio | -0.2989 |
| max_drawdown | 0.1884 |
| cagr | -0.1293 |
| net_avg_win | 80.5121 |
| net_avg_loss | -98.9805 |
| avg_hold_time_bars | 86.0504 |
| exposure | 0.8533 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
