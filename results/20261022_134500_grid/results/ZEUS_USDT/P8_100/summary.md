# EMA Hourly Continuation — ZEUS/USDT P8_100

**Symbol:** ZEUS/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 598 |
| net_profit_factor | 0.4760 |
| net_win_rate | 0.3545 |
| gross_profit_factor | 0.6609 |
| gross_win_rate | 0.3612 |
| sharpe_ratio | -9.3938 |
| sortino_ratio | -4.3476 |
| max_drawdown | 0.9449 |
| cagr | -0.8767 |
| net_avg_win | 40.4123 |
| net_avg_loss | -46.6294 |
| avg_hold_time_bars | 12.5050 |
| exposure | 0.6232 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
