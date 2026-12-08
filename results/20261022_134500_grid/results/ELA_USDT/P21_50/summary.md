# EMA Hourly Continuation — ELA/USDT P21_50

**Symbol:** ELA/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 603 |
| net_profit_factor | 0.3048 |
| net_win_rate | 0.3632 |
| gross_profit_factor | 0.6052 |
| gross_win_rate | 0.3765 |
| sharpe_ratio | -11.2509 |
| sortino_ratio | -5.2954 |
| max_drawdown | 0.9735 |
| cagr | -0.9285 |
| net_avg_win | 19.4799 |
| net_avg_loss | -36.4490 |
| avg_hold_time_bars | 4.7098 |
| exposure | 0.2367 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
