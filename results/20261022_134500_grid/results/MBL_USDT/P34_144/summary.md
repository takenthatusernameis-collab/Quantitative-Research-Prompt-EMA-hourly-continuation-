# EMA Hourly Continuation — MBL/USDT P34_144

**Symbol:** MBL/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 335 |
| net_profit_factor | 0.3515 |
| net_win_rate | 0.3821 |
| gross_profit_factor | 0.6276 |
| gross_win_rate | 0.3910 |
| sharpe_ratio | -7.5062 |
| sortino_ratio | -2.6016 |
| max_drawdown | 0.8373 |
| cagr | -0.7268 |
| net_avg_win | 35.2870 |
| net_avg_loss | -62.0814 |
| avg_hold_time_bars | 16.3343 |
| exposure | 0.4523 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
