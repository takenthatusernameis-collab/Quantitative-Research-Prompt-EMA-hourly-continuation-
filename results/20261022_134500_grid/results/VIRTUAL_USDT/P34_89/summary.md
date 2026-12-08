# EMA Hourly Continuation — VIRTUAL/USDT P34_89

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 374 |
| net_profit_factor | 0.5746 |
| net_win_rate | 0.4652 |
| gross_profit_factor | 0.8780 |
| gross_win_rate | 0.4652 |
| sharpe_ratio | -4.6152 |
| sortino_ratio | -1.6908 |
| max_drawdown | 0.6923 |
| cagr | -0.5596 |
| net_avg_win | 52.6124 |
| net_avg_loss | -79.6612 |
| avg_hold_time_bars | 7.2701 |
| exposure | 0.2247 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
