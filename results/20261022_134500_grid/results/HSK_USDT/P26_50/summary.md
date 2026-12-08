# EMA Hourly Continuation — HSK/USDT P26_50

**Symbol:** HSK/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 432 |
| net_profit_factor | 0.3262 |
| net_win_rate | 0.3611 |
| gross_profit_factor | 0.7424 |
| gross_win_rate | 0.4190 |
| sharpe_ratio | -10.9383 |
| sortino_ratio | -4.3936 |
| max_drawdown | 0.9642 |
| cagr | -0.9051 |
| net_avg_win | 29.8358 |
| net_avg_loss | -51.6934 |
| avg_hold_time_bars | 6.2917 |
| exposure | 0.2247 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
