# EMA Hourly Continuation — CAT/USDT P55_100

**Symbol:** CAT/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 378 |
| net_profit_factor | 0.4494 |
| net_win_rate | 0.4180 |
| gross_profit_factor | 0.7466 |
| gross_win_rate | 0.4233 |
| sharpe_ratio | -6.6504 |
| sortino_ratio | -2.4738 |
| max_drawdown | 0.8061 |
| cagr | -0.6960 |
| net_avg_win | 41.5428 |
| net_avg_loss | -66.3939 |
| avg_hold_time_bars | 5.3307 |
| exposure | 0.1679 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
