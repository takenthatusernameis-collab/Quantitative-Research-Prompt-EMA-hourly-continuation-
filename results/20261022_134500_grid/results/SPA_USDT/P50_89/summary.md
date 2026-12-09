# EMA Hourly Continuation — SPA/USDT P50_89

**Symbol:** SPA/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 401 |
| net_profit_factor | 0.3247 |
| net_win_rate | 0.3840 |
| gross_profit_factor | 0.6835 |
| gross_win_rate | 0.4065 |
| sharpe_ratio | -8.7937 |
| sortino_ratio | -3.4119 |
| max_drawdown | 0.8992 |
| cagr | -0.8107 |
| net_avg_win | 28.0326 |
| net_avg_loss | -53.8212 |
| avg_hold_time_bars | 5.9077 |
| exposure | 0.1974 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
