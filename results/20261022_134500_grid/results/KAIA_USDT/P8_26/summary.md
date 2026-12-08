# EMA Hourly Continuation — KAIA/USDT P8_26

**Symbol:** KAIA/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 806 |
| net_profit_factor | 0.3504 |
| net_win_rate | 0.4330 |
| gross_profit_factor | 0.9163 |
| gross_win_rate | 0.4690 |
| sharpe_ratio | -11.4179 |
| sortino_ratio | -6.1744 |
| max_drawdown | 0.9871 |
| cagr | -0.9569 |
| net_avg_win | 15.2568 |
| net_avg_loss | -33.2481 |
| avg_hold_time_bars | 4.5782 |
| exposure | 0.3050 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
