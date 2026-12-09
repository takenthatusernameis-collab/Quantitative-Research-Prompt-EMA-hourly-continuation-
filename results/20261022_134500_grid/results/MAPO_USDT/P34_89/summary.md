# EMA Hourly Continuation — MAPO/USDT P34_89

**Symbol:** MAPO/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 330 |
| net_profit_factor | 0.2819 |
| net_win_rate | 0.3485 |
| gross_profit_factor | 0.6739 |
| gross_win_rate | 0.3667 |
| sharpe_ratio | -9.4534 |
| sortino_ratio | -3.3390 |
| max_drawdown | 0.9124 |
| cagr | -0.8221 |
| net_avg_win | 30.9337 |
| net_avg_loss | -58.6879 |
| avg_hold_time_bars | 9.6364 |
| exposure | 0.2650 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
