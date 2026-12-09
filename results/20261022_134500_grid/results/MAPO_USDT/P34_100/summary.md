# EMA Hourly Continuation — MAPO/USDT P34_100

**Symbol:** MAPO/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 300 |
| net_profit_factor | 0.3062 |
| net_win_rate | 0.3533 |
| gross_profit_factor | 0.6766 |
| gross_win_rate | 0.3700 |
| sharpe_ratio | -8.5702 |
| sortino_ratio | -2.8715 |
| max_drawdown | 0.8716 |
| cagr | -0.7690 |
| net_avg_win | 36.0472 |
| net_avg_loss | -64.3144 |
| avg_hold_time_bars | 12.1600 |
| exposure | 0.3040 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
