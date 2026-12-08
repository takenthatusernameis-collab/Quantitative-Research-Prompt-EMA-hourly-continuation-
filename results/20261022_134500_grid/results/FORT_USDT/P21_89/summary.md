# EMA Hourly Continuation — FORT/USDT P21_89

**Symbol:** FORT/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 430 |
| net_profit_factor | 0.4834 |
| net_win_rate | 0.4093 |
| gross_profit_factor | 0.7714 |
| gross_win_rate | 0.4233 |
| sharpe_ratio | -6.3243 |
| sortino_ratio | -2.5019 |
| max_drawdown | 0.8007 |
| cagr | -0.6888 |
| net_avg_win | 42.5604 |
| net_avg_loss | -61.0063 |
| avg_hold_time_bars | 9.7000 |
| exposure | 0.3448 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
