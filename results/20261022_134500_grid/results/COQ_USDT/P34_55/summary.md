# EMA Hourly Continuation — COQ/USDT P34_55

**Symbol:** COQ/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 526 |
| net_profit_factor | 0.3782 |
| net_win_rate | 0.3384 |
| gross_profit_factor | 0.6609 |
| gross_win_rate | 0.3422 |
| sharpe_ratio | -11.0082 |
| sortino_ratio | -4.8788 |
| max_drawdown | 0.9628 |
| cagr | -0.9089 |
| net_avg_win | 32.8811 |
| net_avg_loss | -44.4749 |
| avg_hold_time_bars | 2.9639 |
| exposure | 0.1299 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
