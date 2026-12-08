# EMA Hourly Continuation — ADX/USDT P26_144

**Symbol:** ADX/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 232 |
| net_profit_factor | 0.6276 |
| net_win_rate | 0.5086 |
| gross_profit_factor | 1.0635 |
| gross_win_rate | 0.5216 |
| sharpe_ratio | -2.8141 |
| sortino_ratio | -0.8146 |
| max_drawdown | 0.4736 |
| cagr | -0.3273 |
| net_avg_win | 59.8501 |
| net_avg_loss | -98.7062 |
| avg_hold_time_bars | 23.1983 |
| exposure | 0.4485 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
