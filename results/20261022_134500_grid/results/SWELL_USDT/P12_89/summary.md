# EMA Hourly Continuation — SWELL/USDT P12_89

**Symbol:** SWELL/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 514 |
| net_profit_factor | 0.5090 |
| net_win_rate | 0.4086 |
| gross_profit_factor | 0.7280 |
| gross_win_rate | 0.4125 |
| sharpe_ratio | -6.9065 |
| sortino_ratio | -2.9713 |
| max_drawdown | 0.8708 |
| cagr | -0.7594 |
| net_avg_win | 42.3553 |
| net_avg_loss | -57.4793 |
| avg_hold_time_bars | 10.6809 |
| exposure | 0.4575 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
