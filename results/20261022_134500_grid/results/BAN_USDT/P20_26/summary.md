# EMA Hourly Continuation — BAN/USDT P20_26

**Symbol:** BAN/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 646 |
| net_profit_factor | 0.2322 |
| net_win_rate | 0.3375 |
| gross_profit_factor | 0.6485 |
| gross_win_rate | 0.4180 |
| sharpe_ratio | -14.4249 |
| sortino_ratio | -7.1841 |
| max_drawdown | 0.9944 |
| cagr | -0.9772 |
| net_avg_win | 13.7966 |
| net_avg_loss | -30.2602 |
| avg_hold_time_bars | 3.1037 |
| exposure | 0.1671 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
