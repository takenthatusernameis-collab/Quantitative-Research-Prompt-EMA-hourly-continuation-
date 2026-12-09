# EMA Hourly Continuation — SPA/USDT P21_26

**Symbol:** SPA/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 552 |
| net_profit_factor | 0.1546 |
| net_win_rate | 0.2989 |
| gross_profit_factor | 0.6301 |
| gross_win_rate | 0.3768 |
| sharpe_ratio | -15.1037 |
| sortino_ratio | -7.1442 |
| max_drawdown | 0.9946 |
| cagr | -0.9774 |
| net_avg_win | 11.0253 |
| net_avg_loss | -30.3967 |
| avg_hold_time_bars | 2.9819 |
| exposure | 0.1372 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
