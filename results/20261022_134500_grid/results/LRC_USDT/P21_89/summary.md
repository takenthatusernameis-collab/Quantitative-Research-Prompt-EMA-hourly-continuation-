# EMA Hourly Continuation — LRC/USDT P21_89

**Symbol:** LRC/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 544 |
| net_profit_factor | 0.4542 |
| net_win_rate | 0.3989 |
| gross_profit_factor | 0.7648 |
| gross_win_rate | 0.4173 |
| sharpe_ratio | -8.1195 |
| sortino_ratio | -3.6102 |
| max_drawdown | 0.9100 |
| cagr | -0.8253 |
| net_avg_win | 34.8373 |
| net_avg_loss | -50.8974 |
| avg_hold_time_bars | 7.9926 |
| exposure | 0.3623 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
