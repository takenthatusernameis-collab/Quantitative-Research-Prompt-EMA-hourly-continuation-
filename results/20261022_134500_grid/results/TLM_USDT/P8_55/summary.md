# EMA Hourly Continuation — TLM/USDT P8_55

**Symbol:** TLM/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 631 |
| net_profit_factor | 0.4445 |
| net_win_rate | 0.4136 |
| gross_profit_factor | 0.7390 |
| gross_win_rate | 0.4358 |
| sharpe_ratio | -7.9098 |
| sortino_ratio | -3.7708 |
| max_drawdown | 0.9212 |
| cagr | -0.8360 |
| net_avg_win | 28.1306 |
| net_avg_loss | -44.6445 |
| avg_hold_time_bars | 8.6593 |
| exposure | 0.4516 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
