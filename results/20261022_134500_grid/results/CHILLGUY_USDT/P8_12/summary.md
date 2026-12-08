# EMA Hourly Continuation — CHILLGUY/USDT P8_12

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1014 |
| net_profit_factor | 0.3034 |
| net_win_rate | 0.3777 |
| gross_profit_factor | 0.7006 |
| gross_win_rate | 0.4221 |
| sharpe_ratio | -15.5118 |
| sortino_ratio | -9.4957 |
| max_drawdown | 0.9988 |
| cagr | -0.9924 |
| net_avg_win | 11.3562 |
| net_avg_loss | -22.7210 |
| avg_hold_time_bars | 2.0809 |
| exposure | 0.1758 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
