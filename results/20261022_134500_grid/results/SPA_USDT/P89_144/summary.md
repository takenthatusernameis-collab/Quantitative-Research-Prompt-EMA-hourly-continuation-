# EMA Hourly Continuation — SPA/USDT P89_144

**Symbol:** SPA/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 314 |
| net_profit_factor | 0.3067 |
| net_win_rate | 0.3822 |
| gross_profit_factor | 0.6320 |
| gross_win_rate | 0.4045 |
| sharpe_ratio | -7.6229 |
| sortino_ratio | -2.5985 |
| max_drawdown | 0.8357 |
| cagr | -0.7226 |
| net_avg_win | 30.5011 |
| net_avg_loss | -61.5108 |
| avg_hold_time_bars | 7.2389 |
| exposure | 0.1894 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
