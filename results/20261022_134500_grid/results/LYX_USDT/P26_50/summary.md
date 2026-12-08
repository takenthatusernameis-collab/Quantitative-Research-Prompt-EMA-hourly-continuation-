# EMA Hourly Continuation — LYX/USDT P26_50

**Symbol:** LYX/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 625 |
| net_profit_factor | 0.3410 |
| net_win_rate | 0.3440 |
| gross_profit_factor | 0.5841 |
| gross_win_rate | 0.3600 |
| sharpe_ratio | -11.4821 |
| sortino_ratio | -5.4939 |
| max_drawdown | 0.9766 |
| cagr | -0.9344 |
| net_avg_win | 23.4890 |
| net_avg_loss | -36.1230 |
| avg_hold_time_bars | 4.1728 |
| exposure | 0.2173 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
