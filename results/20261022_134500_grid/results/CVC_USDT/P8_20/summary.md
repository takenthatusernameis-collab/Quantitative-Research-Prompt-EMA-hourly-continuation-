# EMA Hourly Continuation — CVC/USDT P8_20

**Symbol:** CVC/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 594 |
| net_profit_factor | 0.4239 |
| net_win_rate | 0.4444 |
| gross_profit_factor | 0.8942 |
| gross_win_rate | 0.4630 |
| sharpe_ratio | -8.7708 |
| sortino_ratio | -4.1185 |
| max_drawdown | 0.9406 |
| cagr | -0.8675 |
| net_avg_win | 26.1254 |
| net_avg_loss | -49.3025 |
| avg_hold_time_bars | 5.7340 |
| exposure | 0.2838 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
