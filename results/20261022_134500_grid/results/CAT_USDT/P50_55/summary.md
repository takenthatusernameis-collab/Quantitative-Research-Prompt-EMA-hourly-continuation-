# EMA Hourly Continuation — CAT/USDT P50_55

**Symbol:** CAT/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 499 |
| net_profit_factor | 0.1989 |
| net_win_rate | 0.3106 |
| gross_profit_factor | 0.5910 |
| gross_win_rate | 0.3567 |
| sharpe_ratio | -14.0758 |
| sortino_ratio | -6.3285 |
| max_drawdown | 0.9893 |
| cagr | -0.9634 |
| net_avg_win | 15.8420 |
| net_avg_loss | -35.8948 |
| avg_hold_time_bars | 2.1643 |
| exposure | 0.0900 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
