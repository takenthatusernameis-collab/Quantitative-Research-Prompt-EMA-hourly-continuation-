# EMA Hourly Continuation — PNUT/USDT P21_89

**Symbol:** PNUT/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 416 |
| net_profit_factor | 0.4679 |
| net_win_rate | 0.3990 |
| gross_profit_factor | 0.7415 |
| gross_win_rate | 0.4159 |
| sharpe_ratio | -6.8287 |
| sortino_ratio | -2.6353 |
| max_drawdown | 0.8290 |
| cagr | -0.7216 |
| net_avg_win | 43.9082 |
| net_avg_loss | -62.3137 |
| avg_hold_time_bars | 11.3534 |
| exposure | 0.3904 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
