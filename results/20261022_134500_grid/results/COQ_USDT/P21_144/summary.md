# EMA Hourly Continuation — COQ/USDT P21_144

**Symbol:** COQ/USDT  |  **P_fast:** 21  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 373 |
| net_profit_factor | 0.5215 |
| net_win_rate | 0.3995 |
| gross_profit_factor | 0.7140 |
| gross_win_rate | 0.3995 |
| sharpe_ratio | -5.7898 |
| sortino_ratio | -2.1326 |
| max_drawdown | 0.7654 |
| cagr | -0.6368 |
| net_avg_win | 54.8873 |
| net_avg_loss | -70.0033 |
| avg_hold_time_bars | 14.5550 |
| exposure | 0.4524 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
