# EMA Hourly Continuation — C98/USDT P34_50

**Symbol:** C98/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 496 |
| net_profit_factor | 0.3468 |
| net_win_rate | 0.4153 |
| gross_profit_factor | 0.7694 |
| gross_win_rate | 0.4456 |
| sharpe_ratio | -9.1891 |
| sortino_ratio | -3.9579 |
| max_drawdown | 0.9324 |
| cagr | -0.8588 |
| net_avg_win | 24.0071 |
| net_avg_loss | -49.1750 |
| avg_hold_time_bars | 3.7540 |
| exposure | 0.1552 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
