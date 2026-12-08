# EMA Hourly Continuation — ORAI/USDT P8_34

**Symbol:** ORAI/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 776 |
| net_profit_factor | 0.5903 |
| net_win_rate | 0.4562 |
| gross_profit_factor | 0.9107 |
| gross_win_rate | 0.4601 |
| sharpe_ratio | -6.9778 |
| sortino_ratio | -3.6964 |
| max_drawdown | 0.9142 |
| cagr | -0.8335 |
| net_avg_win | 37.2051 |
| net_avg_loss | -52.8731 |
| avg_hold_time_bars | 5.0090 |
| exposure | 0.3239 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
