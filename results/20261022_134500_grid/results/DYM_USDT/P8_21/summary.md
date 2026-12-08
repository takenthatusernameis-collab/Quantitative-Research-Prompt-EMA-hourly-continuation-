# EMA Hourly Continuation — DYM/USDT P8_21

**Symbol:** DYM/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 761 |
| net_profit_factor | 0.4389 |
| net_win_rate | 0.4560 |
| gross_profit_factor | 0.8472 |
| gross_win_rate | 0.4823 |
| sharpe_ratio | -8.4710 |
| sortino_ratio | -4.4574 |
| max_drawdown | 0.9534 |
| cagr | -0.8860 |
| net_avg_win | 21.3934 |
| net_avg_loss | -40.8527 |
| avg_hold_time_bars | 4.1958 |
| exposure | 0.2661 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
