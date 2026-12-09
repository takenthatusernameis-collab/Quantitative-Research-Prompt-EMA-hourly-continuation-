# EMA Hourly Continuation — POLS/USDT P21_89

**Symbol:** POLS/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 528 |
| net_profit_factor | 0.3921 |
| net_win_rate | 0.3542 |
| gross_profit_factor | 0.6460 |
| gross_win_rate | 0.3636 |
| sharpe_ratio | -9.6106 |
| sortino_ratio | -4.2086 |
| max_drawdown | 0.9418 |
| cagr | -0.8669 |
| net_avg_win | 32.3196 |
| net_avg_loss | -45.1973 |
| avg_hold_time_bars | 9.4110 |
| exposure | 0.4141 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
