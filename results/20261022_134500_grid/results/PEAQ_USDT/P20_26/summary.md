# EMA Hourly Continuation — PEAQ/USDT P20_26

**Symbol:** PEAQ/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 596 |
| net_profit_factor | 0.3166 |
| net_win_rate | 0.3859 |
| gross_profit_factor | 0.6671 |
| gross_win_rate | 0.4144 |
| sharpe_ratio | -11.4826 |
| sortino_ratio | -5.4117 |
| max_drawdown | 0.9787 |
| cagr | -0.9379 |
| net_avg_win | 19.6962 |
| net_avg_loss | -39.0920 |
| avg_hold_time_bars | 2.6007 |
| exposure | 0.1292 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
