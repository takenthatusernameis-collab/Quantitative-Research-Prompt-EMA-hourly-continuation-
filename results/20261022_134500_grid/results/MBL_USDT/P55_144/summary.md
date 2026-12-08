# EMA Hourly Continuation — MBL/USDT P55_144

**Symbol:** MBL/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 307 |
| net_profit_factor | 0.3537 |
| net_win_rate | 0.3876 |
| gross_profit_factor | 0.6872 |
| gross_win_rate | 0.4039 |
| sharpe_ratio | -7.2335 |
| sortino_ratio | -2.4070 |
| max_drawdown | 0.8159 |
| cagr | -0.7011 |
| net_avg_win | 37.3044 |
| net_avg_loss | -66.7677 |
| avg_hold_time_bars | 13.7590 |
| exposure | 0.3491 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
