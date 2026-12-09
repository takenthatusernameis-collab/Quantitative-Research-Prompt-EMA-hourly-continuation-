# EMA Hourly Continuation — MAPO/USDT P8_21

**Symbol:** MAPO/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 506 |
| net_profit_factor | 0.1273 |
| net_win_rate | 0.2668 |
| gross_profit_factor | 0.7902 |
| gross_win_rate | 0.3498 |
| sharpe_ratio | -16.8733 |
| sortino_ratio | -8.1150 |
| max_drawdown | 0.9981 |
| cagr | -0.9895 |
| net_avg_win | 10.7816 |
| net_avg_loss | -30.8249 |
| avg_hold_time_bars | 12.7609 |
| exposure | 0.5381 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
