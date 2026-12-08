# EMA Hourly Continuation — GOAT/USDT P50_55

**Symbol:** GOAT/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 485 |
| net_profit_factor | 0.1837 |
| net_win_rate | 0.3505 |
| gross_profit_factor | 0.5945 |
| gross_win_rate | 0.4186 |
| sharpe_ratio | -12.6758 |
| sortino_ratio | -5.5562 |
| max_drawdown | 0.9809 |
| cagr | -0.9427 |
| net_avg_win | 12.9806 |
| net_avg_loss | -38.1403 |
| avg_hold_time_bars | 2.1608 |
| exposure | 0.0866 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
