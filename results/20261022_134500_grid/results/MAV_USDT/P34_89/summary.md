# EMA Hourly Continuation — MAV/USDT P34_89

**Symbol:** MAV/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 339 |
| net_profit_factor | 0.5446 |
| net_win_rate | 0.4484 |
| gross_profit_factor | 0.8843 |
| gross_win_rate | 0.4572 |
| sharpe_ratio | -5.0053 |
| sortino_ratio | -1.7513 |
| max_drawdown | 0.6888 |
| cagr | -0.5656 |
| net_avg_win | 53.7962 |
| net_avg_loss | -80.2969 |
| avg_hold_time_bars | 8.8407 |
| exposure | 0.2477 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
