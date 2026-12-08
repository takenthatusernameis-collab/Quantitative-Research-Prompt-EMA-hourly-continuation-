# EMA Hourly Continuation — LYX/USDT P50_89

**Symbol:** LYX/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 435 |
| net_profit_factor | 0.3930 |
| net_win_rate | 0.3770 |
| gross_profit_factor | 0.5925 |
| gross_win_rate | 0.3793 |
| sharpe_ratio | -7.8701 |
| sortino_ratio | -3.1364 |
| max_drawdown | 0.8729 |
| cagr | -0.7782 |
| net_avg_win | 34.4564 |
| net_avg_loss | -53.0617 |
| avg_hold_time_bars | 4.9931 |
| exposure | 0.1810 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
