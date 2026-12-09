# EMA Hourly Continuation — POLS/USDT P26_100

**Symbol:** POLS/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 496 |
| net_profit_factor | 0.3676 |
| net_win_rate | 0.3528 |
| gross_profit_factor | 0.6175 |
| gross_win_rate | 0.3629 |
| sharpe_ratio | -9.7086 |
| sortino_ratio | -4.1054 |
| max_drawdown | 0.9422 |
| cagr | -0.8674 |
| net_avg_win | 31.1255 |
| net_avg_loss | -46.1652 |
| avg_hold_time_bars | 9.0565 |
| exposure | 0.3743 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
