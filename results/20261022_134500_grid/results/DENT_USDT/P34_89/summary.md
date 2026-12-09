# EMA Hourly Continuation — DENT/USDT P34_89

**Symbol:** DENT/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 578 |
| net_profit_factor | 0.4148 |
| net_win_rate | 0.3616 |
| gross_profit_factor | 0.6568 |
| gross_win_rate | 0.3651 |
| sharpe_ratio | -9.7263 |
| sortino_ratio | -4.4383 |
| max_drawdown | 0.9508 |
| cagr | -0.8867 |
| net_avg_win | 32.1976 |
| net_avg_loss | -43.9644 |
| avg_hold_time_bars | 5.8374 |
| exposure | 0.2812 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
