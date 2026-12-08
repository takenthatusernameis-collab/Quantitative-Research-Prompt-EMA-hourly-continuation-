# EMA Hourly Continuation — SUKU/USDT P8_21

**Symbol:** SUKU/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1201 |
| net_profit_factor | 0.4094 |
| net_win_rate | 0.4088 |
| gross_profit_factor | 0.9069 |
| gross_win_rate | 0.4371 |
| sharpe_ratio | -10.5668 |
| sortino_ratio | -5.1787 |
| max_drawdown | 0.9985 |
| cagr | -0.9256 |
| net_avg_win | 14.0997 |
| net_avg_loss | -23.8145 |
| avg_hold_time_bars | 4.5795 |
| exposure | 0.2500 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
