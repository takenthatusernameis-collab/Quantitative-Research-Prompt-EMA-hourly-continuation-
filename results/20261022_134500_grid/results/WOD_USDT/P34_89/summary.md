# EMA Hourly Continuation — WOD/USDT P34_89

**Symbol:** WOD/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 365 |
| net_profit_factor | 0.3917 |
| net_win_rate | 0.4247 |
| gross_profit_factor | 0.8070 |
| gross_win_rate | 0.4438 |
| sharpe_ratio | -6.4046 |
| sortino_ratio | -2.2887 |
| max_drawdown | 0.8026 |
| cagr | -0.6923 |
| net_avg_win | 33.2772 |
| net_avg_loss | -62.7029 |
| avg_hold_time_bars | 8.7671 |
| exposure | 0.2667 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
