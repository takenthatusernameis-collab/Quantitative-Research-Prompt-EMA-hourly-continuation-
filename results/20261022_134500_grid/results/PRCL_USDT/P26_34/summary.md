# EMA Hourly Continuation — PRCL/USDT P26_34

**Symbol:** PRCL/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 608 |
| net_profit_factor | 0.3075 |
| net_win_rate | 0.3536 |
| gross_profit_factor | 0.6630 |
| gross_win_rate | 0.4030 |
| sharpe_ratio | -12.2098 |
| sortino_ratio | -5.8227 |
| max_drawdown | 0.9824 |
| cagr | -0.9464 |
| net_avg_win | 20.2859 |
| net_avg_loss | -36.0955 |
| avg_hold_time_bars | 2.3684 |
| exposure | 0.1190 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
