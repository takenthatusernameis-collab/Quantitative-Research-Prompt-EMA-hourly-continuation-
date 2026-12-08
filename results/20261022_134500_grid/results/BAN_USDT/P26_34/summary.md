# EMA Hourly Continuation — BAN/USDT P26_34

**Symbol:** BAN/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 592 |
| net_profit_factor | 0.2418 |
| net_win_rate | 0.3598 |
| gross_profit_factor | 0.5934 |
| gross_win_rate | 0.4122 |
| sharpe_ratio | -13.0061 |
| sortino_ratio | -6.1785 |
| max_drawdown | 0.9867 |
| cagr | -0.9570 |
| net_avg_win | 14.7707 |
| net_avg_loss | -34.3322 |
| avg_hold_time_bars | 3.3378 |
| exposure | 0.1647 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
