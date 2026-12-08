# EMA Hourly Continuation — SPX/USDT P12_20

**Symbol:** SPX/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 845 |
| net_profit_factor | 0.4468 |
| net_win_rate | 0.4107 |
| gross_profit_factor | 0.8451 |
| gross_win_rate | 0.4331 |
| sharpe_ratio | -12.0098 |
| sortino_ratio | -6.6490 |
| max_drawdown | 0.9910 |
| cagr | -0.9665 |
| net_avg_win | 23.0653 |
| net_avg_loss | -35.9674 |
| avg_hold_time_bars | 2.2675 |
| exposure | 0.1584 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
