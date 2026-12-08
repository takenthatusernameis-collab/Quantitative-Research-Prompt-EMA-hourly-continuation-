# EMA Hourly Continuation — FORT/USDT P100_144

**Symbol:** FORT/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 285 |
| net_profit_factor | 0.3364 |
| net_win_rate | 0.3754 |
| gross_profit_factor | 0.6573 |
| gross_win_rate | 0.3965 |
| sharpe_ratio | -6.9544 |
| sortino_ratio | -2.2517 |
| max_drawdown | 0.7833 |
| cagr | -0.6600 |
| net_avg_win | 36.6933 |
| net_avg_loss | -65.5731 |
| avg_hold_time_bars | 6.0561 |
| exposure | 0.1427 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
