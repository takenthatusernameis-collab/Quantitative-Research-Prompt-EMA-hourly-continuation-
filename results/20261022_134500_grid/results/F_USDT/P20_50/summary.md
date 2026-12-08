# EMA Hourly Continuation — F/USDT P20_50

**Symbol:** F/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 530 |
| net_profit_factor | 0.4831 |
| net_win_rate | 0.4321 |
| gross_profit_factor | 0.8865 |
| gross_win_rate | 0.4585 |
| sharpe_ratio | -7.6118 |
| sortino_ratio | -3.3551 |
| max_drawdown | 0.8981 |
| cagr | -0.8051 |
| net_avg_win | 36.4661 |
| net_avg_loss | -57.4292 |
| avg_hold_time_bars | 6.9038 |
| exposure | 0.3049 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
