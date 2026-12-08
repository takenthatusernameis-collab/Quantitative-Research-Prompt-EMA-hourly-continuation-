# EMA Hourly Continuation — VERONA/USDT P21_50

**Symbol:** VERONA/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 414 |
| net_profit_factor | 0.3667 |
| net_win_rate | 0.3792 |
| gross_profit_factor | 0.6854 |
| gross_win_rate | 0.4058 |
| sharpe_ratio | -8.5011 |
| sortino_ratio | -3.3316 |
| max_drawdown | 0.8983 |
| cagr | -0.8049 |
| net_avg_win | 32.9541 |
| net_avg_loss | -54.8928 |
| avg_hold_time_bars | 5.9783 |
| exposure | 0.2062 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
