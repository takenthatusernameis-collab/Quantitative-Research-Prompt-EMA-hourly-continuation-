# EMA Hourly Continuation — XAVA/USDT P21_89

**Symbol:** XAVA/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 305 |
| net_profit_factor | 0.3028 |
| net_win_rate | 0.3967 |
| gross_profit_factor | 0.6925 |
| gross_win_rate | 0.4164 |
| sharpe_ratio | -7.7084 |
| sortino_ratio | -2.5716 |
| max_drawdown | 0.8569 |
| cagr | -0.7451 |
| net_avg_win | 30.3811 |
| net_avg_loss | -65.9699 |
| avg_hold_time_bars | 16.7508 |
| exposure | 0.4258 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
