# EMA Hourly Continuation — POLS/USDT P8_89

**Symbol:** POLS/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 574 |
| net_profit_factor | 0.3231 |
| net_win_rate | 0.3380 |
| gross_profit_factor | 0.5418 |
| gross_win_rate | 0.3467 |
| sharpe_ratio | -10.5728 |
| sortino_ratio | -4.8281 |
| max_drawdown | 0.9599 |
| cagr | -0.9018 |
| net_avg_win | 23.5766 |
| net_avg_loss | -37.2570 |
| avg_hold_time_bars | 12.2857 |
| exposure | 0.5877 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
