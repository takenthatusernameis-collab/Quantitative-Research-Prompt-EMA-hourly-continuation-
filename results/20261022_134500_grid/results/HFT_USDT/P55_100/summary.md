# EMA Hourly Continuation — HFT/USDT P55_100

**Symbol:** HFT/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 385 |
| net_profit_factor | 0.5008 |
| net_win_rate | 0.4416 |
| gross_profit_factor | 0.8253 |
| gross_win_rate | 0.4468 |
| sharpe_ratio | -5.5338 |
| sortino_ratio | -2.0587 |
| max_drawdown | 0.7481 |
| cagr | -0.6291 |
| net_avg_win | 44.0086 |
| net_avg_loss | -69.4881 |
| avg_hold_time_bars | 5.0182 |
| exposure | 0.1597 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
