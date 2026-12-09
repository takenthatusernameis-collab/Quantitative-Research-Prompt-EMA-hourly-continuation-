# EMA Hourly Continuation — TOKEN/USDT P21_34

**Symbol:** TOKEN/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 605 |
| net_profit_factor | 0.3438 |
| net_win_rate | 0.4083 |
| gross_profit_factor | 0.7629 |
| gross_win_rate | 0.4331 |
| sharpe_ratio | -11.1094 |
| sortino_ratio | -5.2738 |
| max_drawdown | 0.9749 |
| cagr | -0.9320 |
| net_avg_win | 20.6751 |
| net_avg_loss | -41.4953 |
| avg_hold_time_bars | 2.9802 |
| exposure | 0.1502 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
