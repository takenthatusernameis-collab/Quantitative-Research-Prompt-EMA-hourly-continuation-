# EMA Hourly Continuation — SUPRA/USDT P34_89

**Symbol:** SUPRA/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 476 |
| net_profit_factor | 0.4557 |
| net_win_rate | 0.4076 |
| gross_profit_factor | 0.6614 |
| gross_win_rate | 0.4076 |
| sharpe_ratio | -7.0052 |
| sortino_ratio | -2.9026 |
| max_drawdown | 0.8577 |
| cagr | -0.7549 |
| net_avg_win | 36.8674 |
| net_avg_loss | -55.6572 |
| avg_hold_time_bars | 5.1303 |
| exposure | 0.2035 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
