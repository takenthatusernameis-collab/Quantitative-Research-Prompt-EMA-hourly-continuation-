# EMA Hourly Continuation — SPA/USDT P144_200

**Symbol:** SPA/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 266 |
| net_profit_factor | 0.2762 |
| net_win_rate | 0.3910 |
| gross_profit_factor | 0.5892 |
| gross_win_rate | 0.3985 |
| sharpe_ratio | -7.2993 |
| sortino_ratio | -2.2925 |
| max_drawdown | 0.8140 |
| cagr | -0.6894 |
| net_avg_win | 29.2990 |
| net_avg_loss | -68.0949 |
| avg_hold_time_bars | 5.7519 |
| exposure | 0.1275 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
