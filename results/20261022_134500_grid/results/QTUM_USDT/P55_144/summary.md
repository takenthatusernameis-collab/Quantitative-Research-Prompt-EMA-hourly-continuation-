# EMA Hourly Continuation — QTUM/USDT P55_144

**Symbol:** QTUM/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 232 |
| net_profit_factor | 0.4858 |
| net_win_rate | 0.4310 |
| gross_profit_factor | 0.8431 |
| gross_win_rate | 0.4526 |
| sharpe_ratio | -4.5974 |
| sortino_ratio | -1.3484 |
| max_drawdown | 0.5803 |
| cagr | -0.4694 |
| net_avg_win | 54.8107 |
| net_avg_loss | -85.4822 |
| avg_hold_time_bars | 16.1509 |
| exposure | 0.3123 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
