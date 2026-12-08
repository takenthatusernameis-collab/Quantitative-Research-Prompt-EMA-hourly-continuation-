# EMA Hourly Continuation — LUMIA/USDT P8_26

**Symbol:** LUMIA/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 659 |
| net_profit_factor | 0.4523 |
| net_win_rate | 0.4294 |
| gross_profit_factor | 0.8012 |
| gross_win_rate | 0.4461 |
| sharpe_ratio | -8.4443 |
| sortino_ratio | -4.1023 |
| max_drawdown | 0.9402 |
| cagr | -0.8661 |
| net_avg_win | 27.3611 |
| net_avg_loss | -45.5345 |
| avg_hold_time_bars | 8.3354 |
| exposure | 0.4540 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
