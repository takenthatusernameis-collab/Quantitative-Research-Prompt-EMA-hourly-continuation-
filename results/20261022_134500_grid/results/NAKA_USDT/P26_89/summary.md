# EMA Hourly Continuation — NAKA/USDT P26_89

**Symbol:** NAKA/USDT  |  **P_fast:** 26  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 339 |
| net_profit_factor | 0.5939 |
| net_win_rate | 0.4690 |
| gross_profit_factor | 1.0001 |
| gross_win_rate | 0.4838 |
| sharpe_ratio | -4.9350 |
| sortino_ratio | -1.6816 |
| max_drawdown | 0.7333 |
| cagr | -0.5895 |
| net_avg_win | 64.8211 |
| net_avg_loss | -96.4032 |
| avg_hold_time_bars | 12.0059 |
| exposure | 0.3392 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
