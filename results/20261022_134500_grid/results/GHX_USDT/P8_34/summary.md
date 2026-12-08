# EMA Hourly Continuation — GHX/USDT P8_34

**Symbol:** GHX/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 724 |
| net_profit_factor | 0.3075 |
| net_win_rate | 0.3771 |
| gross_profit_factor | 0.6220 |
| gross_win_rate | 0.4047 |
| sharpe_ratio | -12.1829 |
| sortino_ratio | -6.2541 |
| max_drawdown | 0.9874 |
| cagr | -0.9584 |
| net_avg_win | 16.0571 |
| net_avg_loss | -31.6081 |
| avg_hold_time_bars | 5.4765 |
| exposure | 0.3304 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
