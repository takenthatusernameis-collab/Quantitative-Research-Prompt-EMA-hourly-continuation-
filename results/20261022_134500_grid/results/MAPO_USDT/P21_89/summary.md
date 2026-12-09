# EMA Hourly Continuation — MAPO/USDT P21_89

**Symbol:** MAPO/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 340 |
| net_profit_factor | 0.3104 |
| net_win_rate | 0.3588 |
| gross_profit_factor | 0.6992 |
| gross_win_rate | 0.3765 |
| sharpe_ratio | -9.0549 |
| sortino_ratio | -3.2069 |
| max_drawdown | 0.9005 |
| cagr | -0.8096 |
| net_avg_win | 33.0896 |
| net_avg_loss | -59.6600 |
| avg_hold_time_bars | 13.3794 |
| exposure | 0.3791 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
