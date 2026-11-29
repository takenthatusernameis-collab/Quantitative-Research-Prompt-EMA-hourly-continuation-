# EMA Hourly Continuation — HEART/USDT P8_144

**Symbol:** HEART/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 455 |
| net_profit_factor | 0.5537 |
| net_win_rate | 0.4462 |
| gross_profit_factor | 0.7848 |
| gross_win_rate | 0.4505 |
| sharpe_ratio | -3.5641 |
| sortino_ratio | -1.0508 |
| max_drawdown | 0.7403 |
| cagr | -0.4058 |
| net_avg_win | 44.5789 |
| net_avg_loss | -64.8555 |
| avg_hold_time_bars | 35.3582 |
| exposure | 0.7313 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
