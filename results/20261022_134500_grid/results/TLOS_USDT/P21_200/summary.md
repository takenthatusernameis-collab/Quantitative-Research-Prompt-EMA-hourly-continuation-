# EMA Hourly Continuation — TLOS/USDT P21_200

**Symbol:** TLOS/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 119 |
| net_profit_factor | 1.0013 |
| net_win_rate | 0.5630 |
| gross_profit_factor | 1.3403 |
| gross_win_rate | 0.5798 |
| sharpe_ratio | 0.0529 |
| sortino_ratio | 0.0112 |
| max_drawdown | 0.1951 |
| cagr | 0.0005 |
| net_avg_win | 83.6008 |
| net_avg_loss | -107.5797 |
| avg_hold_time_bars | 68.7731 |
| exposure | 0.6820 |

Decision label: exploratory signal


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
