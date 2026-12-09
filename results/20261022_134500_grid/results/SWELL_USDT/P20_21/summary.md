# EMA Hourly Continuation — SWELL/USDT P20_21

**Symbol:** SWELL/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 622 |
| net_profit_factor | 0.2080 |
| net_win_rate | 0.2958 |
| gross_profit_factor | 0.7367 |
| gross_win_rate | 0.3633 |
| sharpe_ratio | -16.2261 |
| sortino_ratio | -8.0484 |
| max_drawdown | 0.9977 |
| cagr | -0.9883 |
| net_avg_win | 14.2404 |
| net_avg_loss | -28.7615 |
| avg_hold_time_bars | 2.6447 |
| exposure | 0.1371 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
